import asyncio
import sys
from pathlib import Path

import httpx
import pytest
from fastapi.testclient import TestClient
from scripts import md4a_snapshot as cli


def run(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["md4a_snapshot.py", *map(str, args)])
    return cli.main()


@pytest.mark.parametrize(
    ("url", "path"),
    [
        ("https://example.com/", "example.com/index.html"),
        ("https://sub.example.com/docs/", "sub.example.com/docs/index.html"),
        ("https://example.com/docs", "example.com/docs/index.html"),
        ("https://example.com/docs/page.html?v=2", "example.com/docs/page.html"),
    ],
)
def test_url_layout(url, path):
    item = cli.remote_snapshot(url, "text/html", "sample")
    assert item.folder / item.name == Path(path)


def test_restart_and_content_negotiation(tmp_path, monkeypatch):
    root = tmp_path / "snapshots"
    src = tmp_path / "index.html"
    src.write_text("<h1>First</h1>")
    args = ["--no-serve", "-o", root, "--route", src, "site/docs"]
    assert run(monkeypatch, *args) == 0
    src.write_text("<h1>Second</h1>")
    assert run(monkeypatch, *args) == 0
    directory = root / "site/docs"
    (directory / "aaa.html").write_text("other")
    (directory / "index.md").write_text("markdown index")
    with TestClient(cli.create_app(root, 10000)) as client:
        assert client.get("/site/docs").text == "<h1>First</h1>"
        md = client.get("/site/docs/", headers={"Accept": "text/markdown"})
        assert md.text.strip() == "# First"
        assert client.get("/site/docs/index-2.html").text == "<h1>Second</h1>"
        assert client.head("/site/docs/").status_code == 200
        assert client.get("/site/").status_code == 404
        (directory / "index.html").unlink()
        assert client.get("/site/docs/").text == "markdown index"
        (directory / "index.md").unlink()
        assert client.get("/site/docs/").text == "other"


def test_layouts_and_overwrite(tmp_path, monkeypatch):
    root = tmp_path / "save"
    src = tmp_path / "notes.md"
    src.write_text("one")
    for layout in ("grouped", "per-source", "flat"):
        assert run(monkeypatch, "-o", root, "--layout", layout, src) == 0
    assert (root / "notes-2/notes.md").read_text() == "one"
    assert (root / "notes.md").read_text() == "one"
    src.write_text("two")
    assert run(monkeypatch, "-o", root, "--overwrite-duplicates", src) == 0
    assert (root / "notes/notes.md").read_text() == "two"
    assert run(monkeypatch, "-o", root, "--new-route", src, "notes") == 0
    assert (root / "notes-3/notes.md").read_text() == "two"


def test_prompts_and_separate_serve_root(tmp_path, monkeypatch):
    root = tmp_path / "save"
    serve = tmp_path / "serve"
    serve.mkdir()
    (serve / "index.markdown").write_text("served")
    src = tmp_path / "other.md"
    src.write_text("pulled")
    answers = iter(["nested/custom", "n"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert run(monkeypatch, "-o", root, "-i", src) == 0
    assert not list(root.iterdir())
    monkeypatch.setattr("builtins.input", lambda _: "nested/custom")
    seen = []

    def check(app, **kwargs):
        with TestClient(app) as client:
            seen.append(client.get("/").text)
            assert client.get("/nested/custom/").status_code == 404

    monkeypatch.setattr(cli.uvicorn, "run", check)
    args = ["--serve", "--root-serve-from-dir", serve, "--root-save-dir", root]
    assert run(monkeypatch, *args, "--interactive", "--no-confirm", src) == 0
    assert (root / "nested/custom/other.md").read_text() == "pulled"
    assert run(monkeypatch, *args) == 0
    assert seen == ["served", "served"]


def test_serve_only_snapshot_files(tmp_path):
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "note.html").write_text("outside")
    root = tmp_path / "save"
    root.mkdir()
    (root / "linked").symlink_to(outside)
    (root / "linked.md").symlink_to(outside / "note.html")
    (root / ".hidden.md").write_text("private")
    (root / "raw.txt").write_text("raw")
    with TestClient(cli.create_app(root, 10000)) as client:
        for path in (
            "/",
            "/linked/",
            "/linked/note.html",
            "/linked.md",
            "/.hidden.md",
            "/raw.txt",
        ):
            assert client.get(path).status_code == 404


# Literal public addresses keep md4a's destination check on without a DNS lookup.
SITE = "http://93.184.216.34"


def load(handler, url=f"{SITE}/page", **options):
    """Load a URL from a stand-in site, returning the snapshot and the requests made."""
    seen = []

    def respond(request):
        seen.append((str(request.url), request.headers["accept"]))
        return handler(request)

    probe = cli.MarkdownForAgentsClient(transport=httpx.MockTransport(respond), **options)
    return asyncio.run(cli.load_source(probe, url)), seen


def html_only(request, *, refusal=None):
    if refusal is not None and request.headers["accept"] == "text/markdown":
        return httpx.Response(refusal)
    return httpx.Response(200, html="<h1>Page</h1>")


@pytest.mark.parametrize("refusal", [None, 406])
def test_html_fallback_when_markdown_is_not_served(refusal):
    item, seen = load(lambda request: html_only(request, refusal=refusal))
    assert (item.name, item.content) == ("index.html", "<h1>Page</h1>")
    assert [accept for _, accept in seen] == [
        "text/markdown",
        "text/html, application/xhtml+xml",
    ]


def test_native_markdown_is_saved_without_an_html_request():
    item, seen = load(
        lambda _: httpx.Response(200, text="# Page", headers={"content-type": "text/markdown"})
    )
    assert (item.name, item.content) == ("index.md", "# Page")
    assert len(seen) == 1


def test_html_fallback_follows_redirects_to_the_final_url():
    def handler(request):
        if request.headers["accept"] == "text/markdown":
            return httpx.Response(406)
        if request.url.path == "/page":
            return httpx.Response(302, headers={"location": "/docs/final.html"})
        return httpx.Response(200, html="moved")

    item, _ = load(handler)
    assert item.folder / item.name == Path("93.184.216.34/docs/final.html")


@pytest.mark.parametrize(
    ("location", "message"),
    [
        ("http://10.0.0.1/", "not a public address"),
        ("http://93.184.216.35/", "host is not allowed"),
        ("/page", "too many redirects"),
    ],
)
def test_html_fallback_checks_every_redirect(location, message):
    def handler(request):
        if request.headers["accept"] == "text/markdown":
            return httpx.Response(406)
        return httpx.Response(302, headers={"location": location})

    requested = []

    def record(request):
        requested.append(request.url.host)
        return handler(request)

    with pytest.raises(ValueError, match=message):
        load(record, allowed_hosts={"93.184.216.34", "10.0.0.1"})
    assert set(requested) == {"93.184.216.34"}


@pytest.mark.parametrize(
    ("response", "message"),
    [
        ({"html": "x" * 101}, "exceeds 100 bytes"),
        ({"json": {}}, "unsupported response type application/json"),
    ],
)
def test_html_fallback_refuses_large_and_other_responses(response, message):
    def handler(request):
        if request.headers["accept"] == "text/markdown":
            return httpx.Response(406)
        return httpx.Response(200, **response)

    with pytest.raises(ValueError, match=message):
        load(handler, max_bytes=100)


def test_exit_status_and_when_the_server_starts(tmp_path, monkeypatch, capsys):
    page = tmp_path / "page.html"
    page.write_text("<h1>Page</h1>")
    notes = tmp_path / "notes.md"
    notes.write_text("# Notes")
    served = []
    monkeypatch.setattr(cli.uvicorn, "run", lambda app, **_: served.append(app))
    root = tmp_path / "save"

    assert run(monkeypatch, "-o", root, notes) == 0
    assert served == []
    assert run(monkeypatch, "-o", root, page) == 0
    assert len(served) == 1

    # One bad source fails the batch, keeps the good save, and serves nothing.
    assert run(monkeypatch, "-o", root, tmp_path / "missing.html", page) == 1
    assert len(served) == 1
    assert (root / "page/page-2.html").exists()
    assert "missing.html" in capsys.readouterr().err

    with pytest.raises(SystemExit) as usage:
        run(monkeypatch)
    assert usage.value.code == 2
