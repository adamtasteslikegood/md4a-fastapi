# Markdown snapshots

The snapshot CLI saves local files or remote pages and can serve the saved tree as
HTML or Markdown. Run it as a Python script. The repository's installed `md4a`
command has separate `fetch` and `serve` commands for the discovery service.

## First run

From the repository root, create a dedicated Python 3.11+ environment for the
wrapper. It targets the released library version `0.2.0`, not this checkout, and
uses that version's internal HTTP routing API for HTML fallback. The `Snapshot CLI`
job in CI installs the same pin and runs the same tests.

```sh
cd snapshot-cli
python3 -m venv .venv
.venv/bin/python -m pip install 'md4a-fastapi[server]==0.2.0' pytest
.venv/bin/python -m pytest -q tests/
```

Try a local page first. Run the following in a POSIX shell from `snapshot-cli/`.
The temporary directory keeps the example separate from earlier captures.

```sh
demo=$(mktemp -d)
printf '<h1>Snapshot preview</h1>\n' > "$demo/preview.html"
.venv/bin/python scripts/md4a_snapshot.py -o "$demo/saved" "$demo/preview.html"
```

The CLI saves `preview/preview.html` and starts the server. From a second
terminal, run `curl -H 'Accept: text/markdown' http://127.0.0.1:8000/preview/`.
Expect `# Snapshot preview`. Stop the server with Ctrl-C.

## Remote pulls and saved routes

```sh
.venv/bin/python scripts/md4a_snapshot.py --root-save-dir snapshots https://example.com/
```

The CLI requests native Markdown first and falls back to HTML. An HTML pull
starts a server at `127.0.0.1:8000`. A Markdown-only pull saves and exits.
Use `--serve` to start the server for either format, or `--no-serve` to save
and exit for both. To reopen existing snapshots without fetching them again:

```sh
.venv/bin/python scripts/md4a_snapshot.py --serve --root-serve-from-dir snapshots
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/example.com/
```

**Exit status.** The status says whether the pulls worked, not whether a site serves
Markdown. To tell the two apart, look at the extension of the saved file (`.md` for
native Markdown, `.html` for a fallback) or run `md4a fetch URL`.

| Status | Meaning |
| --- | --- |
| `0` | Every source was saved (or declined at a prompt), as Markdown or HTML. If the server started, this is returned once it stops. |
| `1` | At least one source failed, or the save directory could not be created. Nothing is served. |
| `2` | Invalid command-line options. |
| `3` | The snapshots were saved, but the server could not start, for example because the port is in use. |

A snapshot holds the page body only. Response headers, including a publisher's
`Content-Signal` policy, are neither saved nor served again.

**Default layout.** The final URL after redirects determines the folder. Each
hostname (including subdomain and explicit port) gets a directory. A trailing
slash or extensionless last segment names a directory. Local files use their
filename stem as the directory. Examples below assume HTML responses for the URLs.

| Source | Saved under the root | Directory route |
| --- | --- | --- |
| `https://example.com/` | `example.com/index.html` | `/example.com/` |
| `https://blog.example.com/guide/` | `blog.example.com/guide/index.html` | `/blog.example.com/guide/` |
| `https://blog.example.com/guide/tips.html` | `blog.example.com/guide/tips.html` | `/blog.example.com/guide/` |
| `./notes.md` | `notes/notes.md` | `/notes/` |

Directory URLs choose the first available index in this order: `index.html`,
`index.htm`, `index.xhtml`, `index.md`, `index.markdown`. Otherwise they
serve the first eligible filename alphabetically (case-insensitive). Each file
also has its own URL. Pulling the first example twice leaves the original at
`/example.com/` and the second copy at `/example.com/index-2.html`.

**CLI options**

- `--root-save-dir DIR` (also `-o` or `--output-dir`) defaults to `md4a-snapshots`.
  `--root-serve-from-dir DIR` serves an existing tree and defaults to the save
  root. Every visible HTML or Markdown file under the serve root is eligible,
  including snapshots from earlier runs. The server skips symlinks.
- `--layout grouped` uses the layout above. `--layout per-source` allocates a
  fresh folder for each pull, numbering folder collisions. `--layout flat`
  saves directly under the root and serves files at `/<filename>`.
- `--route SOURCE DIR` pulls that source into a named relative directory.
  `--new-route SOURCE DIR` allocates a fresh directory, adding `-2`, `-3`,
  etc. if needed. Either option can be repeated for different sources.
- `--no-overwrite-duplicates` numbers duplicate files by default.
  `--overwrite-duplicates` (also `--force-overwrite-duplicates`) replaces the
  original filename. `--confirm` asks before each save. `--interactive`
  prompts for each folder and turns confirmation on unless given `--no-confirm`.
- `--quiet` suppresses routine output. `--verbose` reports each source and
  enables server debug logging. Input errors go to stderr. A batch with an
  input error keeps successful saves and exits 1 before serving.

For example, this command saves a separate review copy on every run:

```sh
.venv/bin/python scripts/md4a_snapshot.py --no-serve --new-route https://example.com/ reviews/home
```

Use `--host` and `--port` to change the listening address. URL pulls accept
repeatable `--allowed-host` and optional `--allow-private-addresses`.
Markdown requests convert saved HTML through md4a middleware. Browser HTML
responses use a sandbox policy that disables scripts and external assets.

## Where to change behavior

| Task | Start here |
| --- | --- |
| Change the inputs or HTML fallback | In [md4a_snapshot.py](scripts/md4a_snapshot.py), `load_source` handles local reads and native Markdown discovery. `fetch_html` handles an HTTP 406 or a successful probe without Markdown. When changing this path, preserve per-hop destination checks and the response size limit. |
| Change grouping or duplicate handling | In the same script, `remote_snapshot` maps a final URL to a folder and filename. `destination` applies layout and route options. `save_snapshot` publishes the file and handles filename collisions. |
| Change what a directory URL serves | `create_app` selects a file from the serve root using `index_order`. It hands the file response to the installed md4a middleware for Markdown negotiation. The checkout's [ASGI middleware](../md4a/middleware.py) is the corresponding library implementation. |
| Verify a change | The [wrapper tests](tests/test_md4a_snapshot.py) exercise repeat pulls, negotiation, layouts, prompts, the HTML fallback, exit statuses, and separate save and serve roots. The [token counter tests](tests/test_count_tokens.py) use a stand-in tokenizer, so they need no download. Run both from `snapshot-cli/`. The parent project's default pytest collection targets its own `tests/` directory. |

[count_tokens.py](scripts/count_tokens.py) is an independent utility for measuring
saved text. It uses the optional `tiktoken` dependency. The snapshot CLI can run
without it. To measure a converted page, save the Markdown the server returns:

```sh
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/example.com/ > page.md
.venv/bin/python -m pip install tiktoken
.venv/bin/python scripts/count_tokens.py page.md
```

The first run downloads the tokenizer's vocabulary.
