import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

pytest.importorskip(
    "md4a.client", reason="snapshot CLI requires md4a-fastapi[server]==0.2.0"
)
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
