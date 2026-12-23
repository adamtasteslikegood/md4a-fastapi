"""Responses whose policy or caching headers a body-only store hit would lose."""

from collections.abc import Callable, Iterator
from typing import Any
from wsgiref.util import setup_testing_defaults

import pytest
from fastapi import FastAPI, Request, Response
from fastapi.testclient import TestClient

from md4a import MarkdownForAgentsWSGIMiddleware, MemoryStore, add_md4a

Fetch = Callable[[], tuple[dict[str, str], str]]
Build = Callable[..., Fetch]

HTML = "text/html; charset=utf-8"
NATIVE = "text/markdown; charset=utf-8"


def asgi_fetch(page: dict[str, Any], **options: Any) -> Fetch:
    app = FastAPI()

    @app.get("/")
    def route(request: Request) -> Response:
        return Response(page["body"], media_type=page["type"], headers=dict(page["headers"]))

    add_md4a(app, **options)
    client = TestClient(app)

    def fetch() -> tuple[dict[str, str], str]:
        response = client.get("/", headers={"Accept": "text/markdown"})
        return dict(response.headers), response.text

    return fetch


def wsgi_fetch(page: dict[str, Any], **options: Any) -> Fetch:
    def app(environ: dict[str, Any], start_response: Callable[..., Any]) -> list[bytes]:
        start_response("200 OK", [("Content-Type", page["type"]), *page["headers"]])
        return [page["body"].encode()]

    middleware = MarkdownForAgentsWSGIMiddleware(app, **options)

    def fetch() -> tuple[dict[str, str], str]:
        environ: dict[str, Any] = {"HTTP_ACCEPT": "text/markdown"}
        setup_testing_defaults(environ)
        started: dict[str, str] = {}

        def start_response(status: str, headers: list[tuple[str, str]], exc_info: Any = None):
            started.update((name.lower(), value) for name, value in headers)

        result = middleware(environ, start_response)
        return started, b"".join(result).decode()

    return fetch


@pytest.fixture(params=[asgi_fetch, wsgi_fetch], ids=["asgi", "wsgi"])
def build(request: pytest.FixtureRequest) -> Iterator[Build]:
    yield request.param


@pytest.mark.parametrize("media_type", [HTML, NATIVE], ids=["converted", "native"])
@pytest.mark.parametrize("content_signal", [None, "ai-train=yes"])
@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("Content-Signal", "ai-train=no"),
        ("Cache-Control", "public, max-age=0, s-maxage=604800"),
        ("Cache-Tag", "pages"),
        ("cache-tag", "pages"),
    ],
)
def test_policy_and_caching_headers_are_on_every_markdown_response(
    build: Build, media_type: str, content_signal: str | None, name: str, value: str
) -> None:
    store = MemoryStore()
    page = {"type": media_type, "headers": [(name, value)], "body": "<p>page</p>"}
    fetch = build(page, store=store, content_signal=content_signal)

    assert [fetch()[0].get(name.lower()) for _ in range(3)] == [value] * 3
    assert store.data == {}


def test_edited_tagged_page_is_fresh_on_next_origin_request(build: Build) -> None:
    # Origin only: what a CDN would refill from after a purge. No CDN is involved here.
    page = {"type": HTML, "headers": [("Cache-Tag", "pages")], "body": "<p>old</p>"}
    fetch = build(page)
    assert "old" in fetch()[1]

    page["body"] = "<p>new</p>"
    headers, body = fetch()
    assert "new" in body
    assert headers["cache-tag"] == "pages"


def test_other_application_headers_do_not_stop_storing(build: Build) -> None:
    store = MemoryStore()
    page = {"type": HTML, "headers": [("X-Request-Id", "1")], "body": "<p>page</p>"}
    fetch = build(page, store=store)
    fetch()
    assert set(store.data) == {"/"}

    page["body"] = "<p>edited</p>"
    assert "page" in fetch()[1]


def test_content_already_stored_is_still_served(build: Build) -> None:
    # Entries written before the page set a policy, or by an earlier version.
    store = MemoryStore()
    store.put("/", "# Stored\n")
    page = {"type": HTML, "headers": [("Content-Signal", "ai-train=no")], "body": "<p>page</p>"}
    headers, body = build(page, store=store)()
    assert body == "# Stored\n"
    assert "content-signal" not in headers
