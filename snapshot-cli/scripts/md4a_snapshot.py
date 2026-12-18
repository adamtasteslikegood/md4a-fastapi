"""Fetch and serve page snapshots with md4a-fastapi[server]==0.2.0."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
import tempfile
from dataclasses import dataclass
from itertools import count
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, RedirectResponse
from md4a import add_md4a
from md4a.client import MarkdownForAgentsClient, _RoutingTransport

HTML_TYPES = {"text/html", "application/xhtml+xml"}
MARKDOWN_TYPE = "text/markdown"
LOCAL_TYPES = {
    ".htm": "text/html",
    ".html": "text/html",
    ".xhtml": "text/html",
    ".md": MARKDOWN_TYPE,
    ".markdown": MARKDOWN_TYPE,
}


def media_type(content_type: str) -> str:
    return content_type.partition(";")[0].strip().lower()


async def fetch_html(probe: MarkdownForAgentsClient, url: str) -> tuple[str, str, str]:
    # md4a 0.2.0 exposes no generic GET. Reuse its routing to preserve
    # host restrictions, address pinning, and proxy handling on fallback.
    async with httpx.AsyncClient(
        transport=(
            None
            if probe.allow_private_addresses
            else _RoutingTransport(probe._direct_transport)
        ),
        timeout=probe.timeout,
        follow_redirects=False,
        headers={"Accept": "text/html, application/xhtml+xml"},
    ) as client:
        for _ in range(11):
            probe._validate_url(url)
            route = {} if probe.allow_private_addresses else await probe._route(url)
            request = client.build_request("GET", url, extensions=route)
            response = await client.send(request, stream=True)
            try:
                if response.is_redirect and response.next_request is not None:
                    url = str(response.next_request.url)
                    continue

                response.raise_for_status()
                kind = media_type(response.headers.get("content-type", ""))
                if kind not in HTML_TYPES and kind != MARKDOWN_TYPE:
                    raise ValueError(f"unsupported response type {kind or 'unknown'}")
                body = bytearray()
                async for chunk in response.aiter_bytes():
                    if len(body) + len(chunk) > probe.max_bytes:
                        raise ValueError(f"response exceeds {probe.max_bytes} bytes")
                    body.extend(chunk)
                return (
                    str(response.url),
                    kind,
                    body.decode(response.encoding or "utf-8"),
                )
            finally:
                await response.aclose()
    raise ValueError("too many redirects")


@dataclass(frozen=True)
class Snapshot:
    folder: Path
    name: str
    content: str
    flat_name: str


def component(value: str) -> str:
    if (
        not value
        or value.startswith(".")
        or any(c in "/\\" or not c.isprintable() for c in value)
    ):
        raise ValueError(f"invalid snapshot path component {value!r}")
    return value


def route_path(value: str) -> Path:
    return Path(*(component(part) for part in value.split("/")))


def remote_snapshot(url: str, kind: str, content: str) -> Snapshot:
    parsed = urlsplit(url)
    host = component(parsed.hostname or "")
    if parsed.port is not None:
        host += f":{parsed.port}"
    parts = [component(unquote(part)) for part in parsed.path.split("/") if part]
    directory = not parts or parsed.path.endswith("/") or not Path(parts[-1]).suffix
    leaf = parts[-1] if parts and not parsed.path.endswith("/") else "index"
    name = "index" if directory else parts.pop()
    kind = MARKDOWN_TYPE if kind == MARKDOWN_TYPE else "text/html"

    def with_extension(value: str) -> str:
        if LOCAL_TYPES.get(Path(value).suffix.lower()) == kind:
            return value
        return value + (".md" if kind == MARKDOWN_TYPE else ".html")

    return Snapshot(
        Path(host, *parts), with_extension(name), content, with_extension(leaf)
    )


async def load_source(probe: MarkdownForAgentsClient, source: str) -> Snapshot:
    if urlsplit(source).scheme in {"http", "https"}:
        try:
            result = await probe.fetch(source)
        except httpx.HTTPStatusError as exc:
            if exc.response.status_code != 406:
                raise
            url, kind, content = await fetch_html(probe, source)
        else:
            if result.markdown is not None:
                url, kind, content = result.final_url, MARKDOWN_TYPE, result.markdown
            else:
                url, kind, content = await fetch_html(probe, result.final_url)

        return remote_snapshot(url, kind, content)

    path = Path(source).expanduser()
    kind = LOCAL_TYPES.get(path.suffix.lower())
    if kind is None:
        raise ValueError("expected an HTTP(S) URL, an HTML file, or a Markdown file")
    with path.open("rb") as stream:
        data = stream.read(probe.max_bytes + 1)
    if len(data) > probe.max_bytes:
        raise ValueError(f"file exceeds {probe.max_bytes} bytes")
    return Snapshot(
        Path(component(path.stem)),
        component(path.name),
        data.decode("utf-8-sig"),
        path.name,
    )


def numbered(path: Path, number: int, *, directory: bool = False) -> Path:
    if number == 1:
        return path
    if directory:
        return path.with_name(f"{path.name}-{number}")
    return path.with_name(f"{path.stem}-{number}{path.suffix}")


def make_folder(root: Path, route: Path, fresh: bool) -> Path:
    folder = root
    for i, part in enumerate(route.parts):
        base = folder / component(part)
        if fresh and i == len(route.parts) - 1:
            for number in count(1):
                folder = numbered(base, number, directory=True)
                try:
                    folder.mkdir()
                    break
                except FileExistsError:
                    continue
        else:
            folder = base
            if folder.is_symlink():
                raise ValueError(f"route contains a symlink: {folder}")
            folder.mkdir(exist_ok=True)
    return folder


def save_snapshot(
    folder: Path, name: str, content: str, overwrite: bool = False
) -> Path:
    target = folder / component(name)
    # Publish only complete files, including when multiple pulls race for a name.
    with tempfile.TemporaryDirectory(dir=folder, prefix=".snapshot-") as staging:
        staged = Path(staging) / "content"
        staged.write_text(content, encoding="utf-8")
        if overwrite:
            staged.replace(target)
            return target
        for number in count(1):
            candidate = numbered(target, number)
            try:
                os.link(staged, candidate)
                return candidate
            except FileExistsError:
                continue


def snapshot_file(path: Path) -> bool:
    return (
        not path.name.startswith(".")
        and not path.is_symlink()
        and path.suffix.lower() in LOCAL_TYPES
        and path.is_file()
    )


INDEX_NAMES = ("index.html", "index.htm", "index.xhtml", "index.md", "index.markdown")


def index_order(path: Path) -> tuple[int, str, str]:
    name = path.name.lower()
    priority = INDEX_NAMES.index(name) if name in INDEX_NAMES else len(INDEX_NAMES)
    return priority, name, path.name


def create_app(root: Path, max_bytes: int) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    add_md4a(app, max_html_bytes=max_bytes, cache_responses=False)

    @app.api_route("/{name:path}", methods=["GET", "HEAD"], response_model=None)
    def snapshot(name: str) -> FileResponse | RedirectResponse:
        path = root
        if name:
            try:
                parts = route_path(name.removesuffix("/")).parts
            except ValueError:
                raise HTTPException(status_code=404) from None
            for part in parts:
                path /= part
                if path.is_symlink():
                    raise HTTPException(status_code=404)
        if path.is_dir():
            if name and not name.endswith("/"):
                return RedirectResponse("/" + quote(name) + "/")
            chosen = min(
                (p for p in path.iterdir() if snapshot_file(p)),
                key=index_order,
                default=None,
            )
            if chosen is None:
                raise HTTPException(status_code=404)
            path = chosen
        elif name.endswith("/") or not snapshot_file(path):
            raise HTTPException(status_code=404)
        return FileResponse(
            path,
            media_type=f"{LOCAL_TYPES[path.suffix.lower()]}; charset=utf-8",
            headers={
                "Content-Security-Policy": "sandbox; default-src 'none'; style-src 'unsafe-inline'",
                "X-Content-Type-Options": "nosniff",
            },
        )

    return app


def prompt(message: str) -> str:
    try:
        return input(message).strip()
    except EOFError:
        raise ValueError(
            "prompt requires input; use non-interactive options for automation"
        ) from None


def destination(
    args: argparse.Namespace, source: str, item: Snapshot
) -> tuple[Path, bool]:
    route = item.folder
    fresh = args.layout == "per-source"
    if args.layout == "flat":
        route = Path()
    elif (
        fresh
        and not item.name.startswith("index.")
        and route.name != Path(item.name).stem
    ):
        route /= Path(item.name).stem
    if source in args.routes:
        route, fresh = args.routes[source]
    if args.interactive:
        answer = prompt(f"Folder for {source} [{route}] (. for root): ")
        if answer:
            route = Path() if answer == "." else route_path(answer)
    return route, fresh and bool(route.parts)


async def collect(args: argparse.Namespace) -> tuple[list[Path], bool]:
    hosts = args.allowed_host or os.getenv("MD4A_ALLOWED_HOSTS", "").split(",")
    probe = MarkdownForAgentsClient(
        allowed_hosts={host.strip() for host in hosts if host.strip()} or None,
        allow_private_addresses=args.allow_private_addresses,
        timeout=args.timeout,
        max_bytes=args.max_bytes,
    )
    saved: list[Path] = []
    failed = False
    for source in args.sources:
        try:
            if args.verbose:
                print(f"Loading {source}", flush=True)
            item = await load_source(probe, source)
            if len(item.content.encode("utf-8")) > probe.max_bytes:
                raise ValueError(f"UTF-8 snapshot exceeds {probe.max_bytes} bytes")
            route, fresh = destination(args, source, item)
            name = item.name if route.parts else item.flat_name
            if args.confirm:
                policy = (
                    "replace duplicates"
                    if args.overwrite_duplicates
                    else "number duplicates"
                )
                if fresh:
                    policy += ", create a new folder"
                proposed = args.root_save_dir / route / name
                if prompt(f"Save {proposed} ({policy})? [y/N] ").lower() not in {
                    "y",
                    "yes",
                }:
                    continue
            folder = make_folder(args.root_save_dir, route, fresh)
            path = save_snapshot(folder, name, item.content, args.overwrite_duplicates)
        except (OSError, ValueError, httpx.HTTPError, httpx.InvalidURL) as exc:
            print(f"md4a-snapshot: {source}: {exc}", file=sys.stderr)
            failed = True
            continue
        saved.append(path)
        if not args.quiet:
            print(f"Saved {path}", flush=True)
    return saved, failed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Save URL or local snapshots. Serve the snapshot tree after an HTML pull."
    )
    parser.add_argument("sources", nargs="*", metavar="URL_OR_FILE")
    parser.add_argument(
        "-o",
        "--output-dir",
        "--root-save-dir",
        dest="root_save_dir",
        type=Path,
        default=Path("md4a-snapshots"),
        help="snapshot destination (default: md4a-snapshots)",
    )
    parser.add_argument(
        "--root-serve-from-dir",
        type=Path,
        help="existing tree to serve (default: save directory)",
    )
    parser.add_argument(
        "--layout",
        choices=("grouped", "per-source", "flat"),
        default="grouped",
        help="group by domain/path (default), allocate a fresh folder per pull, or save at the root",
    )
    parser.add_argument(
        "--route",
        action="append",
        nargs=2,
        metavar=("SOURCE", "DIR"),
        help="save this source under a named relative route; repeatable",
    )
    parser.add_argument(
        "--new-route",
        action="append",
        nargs=2,
        metavar=("SOURCE", "DIR"),
        help="allocate a fresh named route for this source; repeatable",
    )
    parser.add_argument(
        "--overwrite-duplicates",
        "--force-overwrite-duplicates",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="replace the original filename (default: number duplicates)",
    )
    parser.add_argument(
        "--interactive",
        "-i",
        action="store_true",
        help="prompt for each destination and confirm each save",
    )
    parser.add_argument(
        "--confirm",
        action=argparse.BooleanOptionalAction,
        help="confirm each save (default: interactive mode only)",
    )
    output = parser.add_mutually_exclusive_group()
    output.add_argument(
        "--quiet", "-q", action="store_true", help="suppress routine output"
    )
    output.add_argument(
        "--verbose", "-v", action="store_true", help="print source and serving details"
    )
    parser.add_argument(
        "--serve",
        action=argparse.BooleanOptionalAction,
        help="force serving (also works without sources) or save only",
    )
    parser.add_argument("--host", default="127.0.0.1", help="server bind address")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--allowed-host", action="append", metavar="HOST")
    parser.add_argument("--allow-private-addresses", action="store_true")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--max-bytes", type=int, default=5_000_000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535 or args.timeout <= 0 or args.max_bytes <= 0:
        parser.error("port must be 1–65535, and timeout and max-bytes must be positive")
    args.routes = {}
    for pairs, fresh in ((args.route, False), (args.new_route, True)):
        for source, value in pairs or []:
            if source in args.routes:
                parser.error(f"multiple route overrides for {source}")
            try:
                args.routes[source] = route_path(value), fresh
            except ValueError as exc:
                parser.error(str(exc))
            if source not in args.sources:
                args.sources.append(source)
    if not args.sources and not args.serve:
        parser.error("provide a source or use --serve to serve existing snapshots")
    if args.confirm is None:
        args.confirm = args.interactive
    root = (args.root_serve_from_dir or args.root_save_dir).expanduser().resolve()
    args.root_save_dir = args.root_save_dir.expanduser().resolve()
    saved = []
    if args.sources:
        try:
            args.root_save_dir.mkdir(parents=True, exist_ok=True)
        except OSError as exc:
            print(f"md4a-snapshot: {exc}", file=sys.stderr)
            return 1
        saved, failed = asyncio.run(collect(args))
        if failed:
            return 1
    if args.serve is None:
        args.serve = any(
            LOCAL_TYPES[path.suffix.lower()] == "text/html" for path in saved
        )
    if args.serve:
        if not root.is_dir():
            parser.error(f"serve directory does not exist: {root}")
        if not args.quiet:
            print(f"Serving {root}", flush=True)
            for path in saved:
                if path.is_relative_to(root):
                    relative = path.relative_to(root)
                    parent = quote(relative.parent.as_posix())
                    directory = "/" if parent == "." else f"/{parent}/"
                    print(
                        f"  {directory}  (file: /{quote(relative.as_posix())})",
                        flush=True,
                    )
        uvicorn.run(
            create_app(root, args.max_bytes),
            host=args.host,
            port=args.port,
            log_level="error" if args.quiet else "debug" if args.verbose else "info",
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
