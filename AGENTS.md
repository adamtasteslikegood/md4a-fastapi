# AGENTS.md

This file tells coding agents how to work safely and consistently in this repository.

## Project overview

`md4a-fastapi` is an early-alpha Python library and service for Markdown for Agents
HTTP content negotiation. It lets FastAPI/ASGI applications respond to
`Accept: text/markdown`, discovers native Markdown representations from remote URLs,
and stores verified or converted Markdown in memory or on disk.

- PyPI distribution: `md4a-fastapi`
- Python import and CLI: `md4a`
- Runtime: Python 3.11 through 3.14
- Framework: FastAPI/Starlette ASGI; a WSGI middleware covers Flask and similar apps
- Build backend: Hatchling; the version is read from `md4a/__init__.py`
- Dependencies: the base install is what the middlewares need (`beautifulsoup4`,
  `markdownify`, `fastapi`). The `server` extra adds `httpx`, `anyio`, and `uvicorn` for
  `client`, `app`, and `cli`. Keep server-only imports out of the middleware modules;
  CI's base-install job checks this.
- License: MIT

## Repository map

- `md4a/middleware.py` — intercepts eligible GET requests, negotiates Markdown,
  invokes providers, converts successful HTML responses, and caches results.
- `md4a/wsgi.py` — `MarkdownForAgentsWSGIMiddleware`, the same behavior for WSGI
  applications. It must not import FastAPI, Starlette, or httpx.
- `md4a/_negotiation.py` — framework-neutral `Accept` parsing, charset lookup, `Vary`
  merging, the HTML representation headers, and HTML-to-Markdown conversion (content
  and strip selectors, `escape_misc`, literal code spans, frontmatter, JSON-LD); shared
  by both middlewares.
- `md4a/client.py` — requests remote URLs with `Accept: text/markdown`; validates
  schemes, redirects, host allowlists, status codes, media type, and response size.
- `md4a/store.py` — `MemoryStore`, filesystem-backed `FileStore`, and the store protocol.
  Both stores support `ttl`, `delete`, and `clear`; the protocol itself is `get`/`put`.
- `md4a/app.py` — standalone FastAPI application with `/health` and `/fetch`.
- `md4a/cli.py` — `md4a fetch` and `md4a serve` commands.
- `md4a/_extras.py` — the error raised when `client`, `app`, or `cli` is used without
  the `server` extra installed.
- `md4a/__init__.py` — public exports, loaded on first use so that `md4a.wsgi` does not
  pull in the ASGI stack, and the canonical runtime `__version__`.
- `tests/` — unit and integration-style tests using pytest and FastAPI TestClient.
- `.github/workflows/` — CI, CodeQL, and PyPI publishing automation.
- `README.md`, `QUICKSTART.md` — user installation and usage documentation.
- `CHANGELOG.md` — release notes; add user-visible changes under `Unreleased`.
- `meta/md4a/` — the `md4a` distribution: no code, depends on `md4a-fastapi==<same
  version>`. `tests/test_md4a_alias.py` keeps its version, pins, and extras in step.
- `CONTRIBUTING.md`, `SECURITY.md` — contributor and vulnerability guidance.

## Request and content flow

For middleware requests:

1. Non-HTTP, non-GET, or requests that do not accept `text/markdown` pass through.
2. Cached or provider-supplied Markdown is returned first.
3. Otherwise, the wrapped application runs normally.
4. Successful HTML may be converted to Markdown and cached.
5. Existing Markdown is cached; JSON and other response types pass through unchanged.
6. Every `GET`/`HEAD` response that is HTML or Markdown, converted or not, carries
   `Vary: Accept` (merged, `Vary: *` kept) unless `vary_html=False`, so shared caches
   keep the representations apart. See README "Caching and CDNs".

For remote discovery, only a response whose media type is exactly `text/markdown`
is considered available. Do not infer availability merely because a body resembles
Markdown.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[test]'
```

If a copied or moved virtual environment has stale launcher paths, recreate it.
Prefer `python -m <tool>` so the intended interpreter is explicit.

## Required local checks

Run before committing:

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest -q
python -m build
python -m twine check dist/*
```

Install `build` and `twine` when needed. Add or update tests for every observable
behavior change, particularly header parsing, content types, `Vary: Accept`,
redirects, allowlists, size limits, error paths, and storage behavior.

## Coding and security invariants

- Preserve ordinary application responses when Markdown negotiation does not apply.
- Do not convert or cache unsuccessful HTML responses as successful Markdown.
- Preserve `Content-Type: text/markdown; charset=utf-8` and `Vary: Accept` semantics.
- On HTML conversion, preserve application headers (including repeated cookies),
  merge `Vary`, recalculate content headers, and discard HTML-specific validators,
  digests, and range metadata. Pass encoded, partial, and trailer-bearing responses
  through unchanged, including their original ASGI messages.
- Content stores do not persist response headers, so responses with their own
  `Content-Signal`, `Cache-Control`, or `Cache-Tag` are never stored
  (`UNSTORABLE_HEADERS` in `md4a/_negotiation.py`). Register security/CORS/auth
  middleware outside md4a so it runs on cache/provider shortcuts; route-level auth
  is bypassed on those paths. Restrict path/query-keyed caches to public content.
- Keep redirect validation active before each outbound request.
- The remote client rejects non-public destination addresses and connects to the
  address it validated; keep that check on every hop and keep the opt-out explicit.
  Direct connections use one transport per hostname, because a pool only sees the
  pinned address; md4a decides proxy-versus-direct itself, following httpx's rules.
- Keep the remote client independent of the async backend: use anyio, not asyncio,
  for timeouts and name resolution. The suite runs one fetch under Trio.
- Treat remote fetching as SSRF-sensitive. Do not weaken scheme or host validation;
  deployments exposed to untrusted callers must set `MD4A_ALLOWED_HOSTS` and should
  also enforce network-level egress controls.
- Bound buffered response bodies and HTML conversion inputs. The middleware buffers
  only successful HTML/Markdown bodies up to `max_html_bytes`; other, streaming, and
  oversized responses must be forwarded as they arrive, unconverted and uncached.
- For WSGI, preserve the application's original iterable when `start_response`
  immediately establishes pass-through, especially `wsgi.file_wrapper`. Eligible
  HTML/Markdown conversion buffers the complete response and does not preserve PEP
  3333 asynchronous block-boundary scheduling; document that streaming HTML is not
  a supported conversion path.
- Treat filesystem paths and cache indexes as security-sensitive.
- Never commit credentials, PyPI tokens, private URLs, or fetched private content.
- Keep `pyproject.toml` version and `md4a.__version__` synchronized. Runtime consumers,
  including the standalone FastAPI app, must read the canonical package version.
- Maintain Python 3.11 compatibility and public typing information (`py.typed`).

## Git and pull requests

Work on `feat/`, `fix/`, `docs/`, or `chore/` branches and open a pull request to
`dev` (default). Reserve protected `main` for release PRs. Use focused conventional-style
commits and a conventional-style PR title. Resolve every review finding by fixing
it, technically rebutting it, or explicitly escalating it. Resolve review threads
before merge and delete merged feature branches.

Required GitHub checks are:

- `Lint`
- `Test (Python 3.11)` through `Test (Python 3.14)`
- `Build package`
- `Analyze (Python)` / CodeQL
- `GitGuardian Security Checks` (provided by a GitHub App/integration, if enabled)

## CI, security, and dependency automation

- `ci.yml` runs on PRs and pushes to `main` and `dev`, and on manual dispatch. It checks
  Ruff lint/format, tests Python 3.11–3.14, builds wheel/sdist artifacts, and runs Twine.
- `release-policy.yml` runs `Release policy (main)` only on PRs to `main`, including
  edits. Keep it read-only, with no job conditions or path filters. Run the pinned
  checker against Git blobs at the event head/base SHAs; never import PR code.
  When changing the checker, update `CHECKER_BLOB` in the workflow with the output
  of `git hash-object .github/scripts/release_policy.py` and review both together.
  After a successful release PR run, require it only in `protect main` as described
  in CONTRIBUTING.md. Do not require a `pypi` deployment before merging.
- `codeql.yml` scans PRs and pushes to `main` and `dev`, runs weekly, and supports manual
  dispatch.
- `dependabot.yml` checks pip and GitHub Actions dependencies every Monday.
- GitHub vulnerability alerts, automated security updates, private vulnerability
  reporting, secret scanning, and protected-main checks are repository controls.

Do not weaken action permissions, required checks, branch protection, or security
scanning without an explicit, documented decision.

## Releases and publishing

`publish.yml` builds and publishes when a GitHub Release is published, with optional
manual dispatch. Publishing uses OIDC Trusted Publishing through the protected
`pypi` GitHub environment; never replace this with a committed or long-lived PyPI
API token.

Before a release:

1. Confirm the PyPI Trusted Publishers for both `md4a-fastapi` and `md4a` match owner
   `adamtasteslikegood`, repository `md4a-fastapi`, workflow `publish.yml`, and
   environment `pypi`.
2. Cut `release/vX.Y.Z` from reviewed `dev` in this repository for a PR to `main`.
   Choose a version higher than `main` with neither `vX.Y.Z` nor `X.Y.Z` tagged.
   Set `__version__` in `md4a/__init__.py` (the
   build reads the version from there), set the same version and `==X.Y.Z` pins in
   `meta/md4a/pyproject.toml`, and move the `CHANGELOG.md` `Unreleased` entries
   under `## [X.Y.Z] - YYYY-MM-DD` (UTC yesterday, today or tomorrow).
3. Run the complete local suite and confirm required PR checks and security scans.
4. Merge through protected `main`, then publish a GitHub Release with a new tag
   `vX.Y.Z` targeting `main`. `publish.yml` rejects commits not on `main` and tags
   that do not match `__version__`; the `pypi` environment waits for approval.
5. Verify the actual PyPI project, artifacts, metadata, and installation afterward.

## Documentation maintenance

Keep this file and all user documentation aligned with real behavior and commands.
Update `AGENTS.md` after material architecture, dependency, workflow, security,
branch-policy, or release-process changes.
