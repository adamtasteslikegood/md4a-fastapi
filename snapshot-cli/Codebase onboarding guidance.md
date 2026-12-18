**Tool Call: mcp__arch-ops-server__startup**
Status: Failed

[codex-acp forwarded startup error] MCP server `arch-ops-server` failed to start: MCP client for `arch-ops-server` failed to start: MCP startup failed: handshaking with MCP server failed: connection closed: initialize response: connection closed: initialize response

## User

[@md4a_snapshot.py](file:///home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py) /$engineering-advanced-skills:codebase-onboarding

## Assistant

I’ll use the codebase-onboarding skill to trace `md4a_snapshot.py`, check how it fits into Artazzen, and verify a local example for the walkthrough.

**Tool Call: cat /home/allisone/.codex/plugins/cache/claude-code-skills/engineering-advanced-skills/2.14.22/skills/codebase-onboarding/{SKILL.md,references/onboarding-template.md,references/output-format-templates.md}**
Status: Completed

Terminal:
```
---
name: "codebase-onboarding"
description: "Explain an unfamiliar repo: architecture brief and onboarding docs. Use whenever someone is new to a codebase, asks how a project is structured or where to start reading."
---

# Codebase Onboarding

**Tier:** POWERFUL
**Category:** Engineering
**Domain:** Documentation / Developer Experience

---

## Overview

Analyze a codebase and generate onboarding documentation for engineers, tech leads, and contractors. This skill is optimized for fast fact-gathering and repeatable onboarding outputs.

## Core Capabilities

- Architecture and stack discovery from repository signals
- Key file and config inventory for new contributors
- Local setup and common-task guidance generation
- Audience-aware documentation framing
- Debugging and contribution checklist scaffolding

---

## When to Use

- Onboarding a new team member or contractor
- Rebuilding stale project docs after large refactors
- Preparing internal handoff documentation
- Creating a standardized onboarding packet for services

---

## Quick Start

```bash
# 1) Gather codebase facts
python3 scripts/codebase_analyzer.py /path/to/repo

# 2) Export machine-readable output
python3 scripts/codebase_analyzer.py /path/to/repo --json

# 3) Use the template to draft onboarding docs
# See references/onboarding-template.md
```

---

## Recommended Workflow

1. Run `scripts/codebase_analyzer.py` against the target repository.
2. Capture key signals: file counts, detected languages, config files, top-level structure.
3. Fill the onboarding template in `references/onboarding-template.md`.
4. Tailor output depth by audience:
   - Junior: setup + guardrails
   - Senior: architecture + operational concerns
   - Contractor: scoped ownership + integration boundaries

---

## Onboarding Document Template

Detailed template and section examples live in:
- `references/onboarding-template.md`
- `references/output-format-templates.md`

---

## Common Pitfalls

- Writing docs without validating setup commands on a clean environment
- Mixing architecture deep-dives into contractor-oriented docs
- Omitting troubleshooting and verification steps
- Letting onboarding docs drift from current repo state

## Best Practices

1. Keep setup instructions executable and time-bounded.
2. Document the "why" for key architectural decisions.
3. Update docs in the same PR as behavior changes.
4. Treat onboarding docs as living operational assets, not one-time deliverables.
# Onboarding Document Template

## README.md - Full Template

```markdown
# [Project Name]

> One-sentence description of what this does and who uses it.

[![CI](https://github.com/org/repo/actions/workflows/ci.yml/badge.svg)](https://github.com/org/repo/actions/workflows/ci.yml)
[![Coverage](https://codecov.io/gh/org/repo/branch/main/graph/badge.svg)](https://codecov.io/gh/org/repo)

## What is this?

[2-3 sentences: problem it solves, who uses it, current state]

**Live:** https://myapp.com
**Staging:** https://staging.myapp.com
**Docs:** https://docs.myapp.com

---

## Quick Start

### Prerequisites

| Tool | Version | Install |
|------|---------|---------|
| Node.js | 20+ | `nvm install 20` |
| pnpm | 8+ | `npm i -g pnpm` |
| Docker | 24+ | [docker.com](https://docker.com) |
| PostgreSQL | 16+ | via Docker (see below) |

### Setup (5 minutes)

```bash
git clone https://github.com/org/repo
cd repo
pnpm install
docker compose up -d
cp .env.example .env
pnpm db:migrate
pnpm db:seed
pnpm dev
pnpm test
```

### Verify it works

- [ ] App loads on localhost
- [ ] Health endpoint returns ok
- [ ] Tests pass

---

## Architecture

### System Overview

```
Browser / Mobile
    |
    v
[Next.js App] <- [Auth]
    |
    +-> [PostgreSQL]
    +-> [Redis]
    +-> [S3]
```

### Tech Stack

| Layer | Technology | Why |
|-------|-----------|-----|
| Frontend | Next.js | SSR + routing |
| Styling | Tailwind + shadcn/ui | Rapid UI |
| API | Route handlers | Co-location |
| Database | PostgreSQL | Relational |
| Queue | BullMQ + Redis | Background jobs |

---

## Key Files

| Path | Purpose |
|------|---------|
| `app/` | Pages and route handlers |
| `src/db/` | Schema and migrations |
| `src/lib/` | Shared utilities |
| `tests/` | Test suites and helpers |
| `.env.example` | Required variables |

---

## Common Developer Tasks

### Add a new API endpoint

```bash
touch app/api/my-resource/route.ts
touch tests/api/my-resource.test.ts
```

### Run a database migration

```bash
pnpm db:generate
pnpm db:migrate
```

### Add a background job

```bash
# Create worker module and enqueue path
```

---

## Debugging Guide

### Common Errors

- Missing environment variable
- Database connectivity failure
- Expired auth token
- Generic 500 in local dev

### Useful SQL Queries

- Slow query checks
- Connection status
- Table bloat checks

### Log Locations

| Environment | Logs |
|-------------|------|
| Local dev | local terminal |
| Production | platform logs |
| Worker | worker process logs |

---

## Contribution Guidelines

### Branch Strategy

- `main` protected
- feature/fix branches with ticket IDs

### PR Requirements

- CI green
- Tests updated
- Why documented
- Self-review completed

### Commit Convention

- `feat(scope): ...`
- `fix(scope): ...`
- `docs: ...`

---

## Audience-Specific Notes

### Junior Developers
- Start with core auth/data modules
- Follow tests as executable examples

### Senior Engineers
- Read ADRs and scaling notes first
- Validate performance/security assumptions early

### Contractors
- Stay within scoped feature boundaries
- Use wrappers for external integrations
```

## Usage Notes

- Keep onboarding setup under 10 minutes where possible.
- Include executable verification checks after each setup phase.
- Prefer links to canonical docs instead of duplicating long content.
- Update this template when stack conventions or tooling change.
# codebase-onboarding reference

## Output Formats

### Notion Export

```javascript
// Use Notion API to create onboarding page
const { Client } = require('@notionhq/client')
const notion = new Client({ auth: process.env.NOTION_TOKEN })

const blocks = markdownToNotionBlocks(onboardingMarkdown) // use notion-to-md
await notion.pages.create({
  parent: { page_id: ONBOARDING_PARENT_PAGE_ID },
  properties: { title: { title: [{ text: { content: 'Engineer Onboarding — MyApp' } }] } },
  children: blocks,
})
```

### Confluence Export

```bash
# Using confluence-cli or REST API
curl -X POST \
  -H "Content-Type: application/json" \
  -u "user@example.com:$CONFLUENCE_TOKEN" \
  "https://yourorg.atlassian.net/wiki/rest/api/content" \
  -d '{
    "type": "page",
    "title": "Codebase Onboarding",
    "space": {"key": "ENG"},
    "body": {
      "storage": {
        "value": "<p>Generated content...</p>",
        "representation": "storage"
      }
    }
  }'
```

---

```


**Tool Call: ls -a .. && nl -ba md4a_snapshot.py**
Status: Completed

Terminal:
```
.
..
.aa
.agent-harness
.claude
.design-sync
.env
.env.example
.envrc
.gemini
.gemstack
.git
.github
.gitignore
.gstack
.idea
.mypy_cache
.prettierignore
.prettierrc
.pytest_cache
.ruff_cache
.venv
.venv2
AGENTS.md
BRANCHING_STRATEGY.md
CHANGELOG.md
CLAUDE.md
CollectionsRegistry.schema.json
DESIGN.md
GEMINI.md
ImageSidecar.schema.json
LICENSE
PLAN.md
Procfile
Readme.md
SeriesRegistry.schema.json
Static
TODOS.md
VERSION
__pycache__
ai_config
ai_config.json
app
app_repro.log
artazzen-design-system
claude-skills
data
docs
ds-bundle
final_test.log
imports
logs
main.py
manage_sidecars.py
md4a-snapshots
new_app
pyproject.toml
pytest.ini
railway.json
requirements.txt
scripts
temp_html.out
temp_md4a.out
temp_pin_html.out
temp_pin_md4a.out
templates
test_data
test_main.http
tests
uv.lock
     1	"""Fetch and serve page snapshots with md4a-fastapi[server]==0.2.0."""
     2	
     3	from __future__ import annotations
     4	
     5	import argparse
     6	import asyncio
     7	import os
     8	import sys
     9	from pathlib import Path
    10	from urllib.parse import quote, unquote, urlsplit
    11	
    12	import httpx
    13	import uvicorn
    14	from fastapi import FastAPI, HTTPException
    15	from fastapi.responses import FileResponse
    16	from md4a import add_md4a
    17	from md4a.client import MarkdownForAgentsClient, _RoutingTransport
    18	
    19	HTML_TYPES = {"text/html", "application/xhtml+xml"}
    20	MARKDOWN_TYPE = "text/markdown"
    21	LOCAL_TYPES = {
    22	    ".htm": "text/html",
    23	    ".html": "text/html",
    24	    ".xhtml": "text/html",
    25	    ".md": MARKDOWN_TYPE,
    26	    ".markdown": MARKDOWN_TYPE,
    27	}
    28	
    29	
    30	def media_type(content_type: str) -> str:
    31	    return content_type.partition(";")[0].strip().lower()
    32	
    33	
    34	async def fetch_html(probe: MarkdownForAgentsClient, url: str) -> tuple[str, str, str]:
    35	    # md4a 0.2.0 exposes no generic GET. Reuse its routing to preserve
    36	    # host restrictions, address pinning, and proxy handling on fallback.
    37	    async with httpx.AsyncClient(
    38	        transport=(
    39	            None
    40	            if probe.allow_private_addresses
    41	            else _RoutingTransport(probe._direct_transport)
    42	        ),
    43	        timeout=probe.timeout,
    44	        follow_redirects=False,
    45	        headers={"Accept": "text/html, application/xhtml+xml"},
    46	    ) as client:
    47	        for _ in range(11):
    48	            probe._validate_url(url)
    49	            route = {} if probe.allow_private_addresses else await probe._route(url)
    50	            request = client.build_request("GET", url, extensions=route)
    51	            response = await client.send(request, stream=True)
    52	            try:
    53	                if response.is_redirect and response.next_request is not None:
    54	                    url = str(response.next_request.url)
    55	                    continue
    56	
    57	                response.raise_for_status()
    58	                kind = media_type(response.headers.get("content-type", ""))
    59	                if kind not in HTML_TYPES and kind != MARKDOWN_TYPE:
    60	                    raise ValueError(f"unsupported response type {kind or 'unknown'}")
    61	                body = bytearray()
    62	                async for chunk in response.aiter_bytes():
    63	                    if len(body) + len(chunk) > probe.max_bytes:
    64	                        raise ValueError(f"response exceeds {probe.max_bytes} bytes")
    65	                    body.extend(chunk)
    66	                return (
    67	                    str(response.url),
    68	                    kind,
    69	                    body.decode(response.encoding or "utf-8"),
    70	                )
    71	            finally:
    72	                await response.aclose()
    73	    raise ValueError("too many redirects")
    74	
    75	
    76	async def load_source(
    77	    probe: MarkdownForAgentsClient, source: str
    78	) -> tuple[str, str, str]:
    79	    if urlsplit(source).scheme in {"http", "https"}:
    80	        try:
    81	            result = await probe.fetch(source)
    82	        except httpx.HTTPStatusError as exc:
    83	            if exc.response.status_code != 406:
    84	                raise
    85	            url, kind, content = await fetch_html(probe, source)
    86	        else:
    87	            if result.markdown is not None:
    88	                url, kind, content = result.final_url, MARKDOWN_TYPE, result.markdown
    89	            else:
    90	                url, kind, content = await fetch_html(probe, result.final_url)
    91	
    92	        name = unquote(urlsplit(url).path.rsplit("/", 1)[-1])
    93	        name = name.replace("/", "_").replace("\\", "_")
    94	        name = "".join(char for char in name if char.isprintable()).strip(". ")
    95	        kind = MARKDOWN_TYPE if kind == MARKDOWN_TYPE else "text/html"
    96	        suffix = ".md" if kind == MARKDOWN_TYPE else ".html"
    97	        name = name or "index"
    98	        if LOCAL_TYPES.get(Path(name).suffix.lower()) != kind:
    99	            name += suffix
   100	        return name, kind, content
   101	
   102	    path = Path(source).expanduser()
   103	    kind = LOCAL_TYPES.get(path.suffix.lower())
   104	    if kind is None:
   105	        raise ValueError("expected an HTTP(S) URL, an HTML file, or a Markdown file")
   106	    with path.open("rb") as stream:
   107	        data = stream.read(probe.max_bytes + 1)
   108	    if len(data) > probe.max_bytes:
   109	        raise ValueError(f"file exceeds {probe.max_bytes} bytes")
   110	    return path.name, kind, data.decode("utf-8-sig")
   111	
   112	
   113	def save_snapshot(folder: Path, name: str, content: str) -> Path:
   114	    path = Path(name)
   115	    index = 1
   116	    while True:
   117	        target = folder / name
   118	        try:
   119	            stream = target.open("x", encoding="utf-8")
   120	        except FileExistsError:
   121	            index += 1
   122	            name = f"{path.stem}-{index}{path.suffix}"
   123	            continue
   124	        with stream:
   125	            stream.write(content)
   126	        return target
   127	
   128	
   129	def create_app(snapshots: dict[str, tuple[Path, str]], max_bytes: int) -> FastAPI:
   130	    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
   131	    add_md4a(app, max_html_bytes=max_bytes, cache_responses=False)
   132	
   133	    @app.api_route("/{name}", methods=["GET", "HEAD"])
   134	    async def snapshot(name: str) -> FileResponse:
   135	        if name not in snapshots:
   136	            raise HTTPException(status_code=404)
   137	        path, kind = snapshots[name]
   138	        return FileResponse(
   139	            path,
   140	            media_type=f"{kind}; charset=utf-8",
   141	            headers={
   142	                "Content-Security-Policy": "sandbox; default-src 'none'; style-src 'unsafe-inline'",
   143	                "X-Content-Type-Options": "nosniff",
   144	            },
   145	        )
   146	
   147	    return app
   148	
   149	
   150	async def collect(
   151	    args: argparse.Namespace,
   152	) -> tuple[dict[str, tuple[Path, str]], bool]:
   153	    hosts = args.allowed_host or os.getenv("MD4A_ALLOWED_HOSTS", "").split(",")
   154	    probe = MarkdownForAgentsClient(
   155	        allowed_hosts={host.strip() for host in hosts if host.strip()} or None,
   156	        allow_private_addresses=args.allow_private_addresses,
   157	        timeout=args.timeout,
   158	        max_bytes=args.max_bytes,
   159	    )
   160	    saved: dict[str, tuple[Path, str]] = {}
   161	    failed = False
   162	    for source in args.sources:
   163	        try:
   164	            name, kind, content = await load_source(probe, source)
   165	            if len(content.encode("utf-8")) > probe.max_bytes:
   166	                raise ValueError(f"UTF-8 snapshot exceeds {probe.max_bytes} bytes")
   167	            path = save_snapshot(args.output_dir, name, content)
   168	        except (OSError, ValueError, httpx.HTTPError, httpx.InvalidURL) as exc:
   169	            print(f"md4a-snapshot: {source}: {exc}", file=sys.stderr)
   170	            failed = True
   171	            continue
   172	        saved[path.name] = (path.resolve(), kind)
   173	        print(f"Saved {path}", flush=True)
   174	    return saved, failed
   175	
   176	
   177	def main() -> int:
   178	    parser = argparse.ArgumentParser(
   179	        description="Save HTML and Markdown snapshots. Serve them if any source is HTML."
   180	    )
   181	    parser.add_argument("sources", nargs="+", metavar="URL_OR_FILE")
   182	    parser.add_argument("-o", "--output-dir", type=Path, default=Path("md4a-snapshots"))
   183	    parser.add_argument("--host", default="127.0.0.1", help="server bind address")
   184	    parser.add_argument("--port", type=int, default=8000)
   185	    parser.add_argument("--allowed-host", action="append", metavar="HOST")
   186	    parser.add_argument("--allow-private-addresses", action="store_true")
   187	    parser.add_argument("--timeout", type=float, default=15.0)
   188	    parser.add_argument("--max-bytes", type=int, default=5_000_000)
   189	    args = parser.parse_args()
   190	    if not 1 <= args.port <= 65535 or args.timeout <= 0 or args.max_bytes <= 0:
   191	        parser.error("port must be 1–65535, and timeout and max-bytes must be positive")
   192	    try:
   193	        args.output_dir.mkdir(parents=True, exist_ok=True)
   194	    except OSError as exc:
   195	        print(f"md4a-snapshot: {exc}", file=sys.stderr)
   196	        return 1
   197	
   198	    saved, failed = asyncio.run(collect(args))
   199	    if failed:
   200	        return 1
   201	    if any(kind == "text/html" for _, kind in saved.values()):
   202	        for name in saved:
   203	            print(f"Serving /{quote(name)}", flush=True)
   204	        uvicorn.run(create_app(saved, args.max_bytes), host=args.host, port=args.port)
   205	    return 0
   206	
   207	
   208	if __name__ == "__main__":
   209	    raise SystemExit(main())

```


**Tool Call: git status --short --branch && rg -n -i 'md4a.snapshot|md4a-fastapi' .. --glob '!AGENTS.md'**
Status: Completed

Terminal:
```
## feat/seed-pr-env-from-bucket...origin/feat/seed-pr-env-from-bucket
 M ../.env.example
 M ../Readme.md
 M ../requirements.txt
 M seed-env-images.sh
 M seed_images.py
 M ../tests/test_main.py
?? ../md4a-snapshots/
?? count_tokens.py
?? md4a_snapshot.py
?? ../temp_html.out
?? ../temp_md4a.out
?? ../temp_pin_html.out
?? ../temp_pin_md4a.out
../Readme.md:170:`md4a-fastapi[server]==0.2.0` installed.
../Readme.md:173:python -m pip install 'md4a-fastapi[server]==0.2.0'
../Readme.md:174:python scripts/md4a_snapshot.py --output-dir snapshots --host 127.0.0.1 --port 8000 \
../scripts/md4a_snapshot.py:1:"""Fetch and serve page snapshots with md4a-fastapi[server]==0.2.0."""
../scripts/md4a_snapshot.py:169:            print(f"md4a-snapshot: {source}: {exc}", file=sys.stderr)
../scripts/md4a_snapshot.py:182:    parser.add_argument("-o", "--output-dir", type=Path, default=Path("md4a-snapshots"))
../scripts/md4a_snapshot.py:195:        print(f"md4a-snapshot: {exc}", file=sys.stderr)

```


**Tool Call: Search for 'Artazzen|md4a.snapshot' in MEMORY.md**
Status: Failed

```json
{
  "exit_code": 1
}
```

**Tool Call: sed -n '156,202p' ../Readme.md && cat ../Procfile**
Status: Completed

Terminal:
```

# API probes
curl http://127.0.0.1:8000/admin/api/new-files
curl -F "files=@image.jpg" http://127.0.0.1:8000/admin/upload
curl http://127.0.0.1:8000/admin/config

# Branch management
bash scripts/ahead-behind.sh                 # Branch divergence vs default
bash scripts/ahead-behind.sh --base dev      # Branch divergence vs dev
```

## Markdown snapshots

Run the standalone wrapper from the repository root in an environment with
`md4a-fastapi[server]==0.2.0` installed.

```sh
python -m pip install 'md4a-fastapi[server]==0.2.0'
python scripts/md4a_snapshot.py --output-dir snapshots --host 127.0.0.1 --port 8000 \
  https://example.com/ ./page.html ./notes.md
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/page.html
```

The wrapper probes URLs for native Markdown first. For a non-Markdown response
or HTTP 406, it requests HTML and saves the result locally. Local inputs accept
UTF-8 HTML and Markdown files. Each saved file gets its own name, with a numeric
suffix if the output directory already contains that name.

A successful Markdown-only batch saves the files and exits 0. If the batch
includes HTML, the server makes each saved file available at its filename until
you stop it. Markdown requests convert the saved HTML through md4a middleware.
Browser requests get the local HTML snapshot in a sandbox with scripts and
external assets disabled. A batch with input errors saves the successful
files and exits 1 before starting the server.

To listen on all interfaces, pass `--host 0.0.0.0` and use the machine's
address in client requests. For URL inputs, `--allowed-host` can be repeated
and `--allow-private-addresses` enables fetching from private origins.

## Development Notes

- Application code lives in the `app/` package; `main.py` is a thin entrypoint/shim. New code goes in the module that owns its layer.
- Follow PEP 8 with type hints and `logging.getLogger(__name__)`.
- Keep handlers asynchronous and avoid blocking I/O on request paths.
- `Static/` is capital-S everywhere; FastAPI mounts it at `/static`.
- Templates use the Techno-Botanical design system from `DESIGN.md`.
- Sidecar JSON must validate against `ImageSidecar.schema.json`.
web: uvicorn main:app --host 0.0.0.0 --port $PORT --proxy-headers --forwarded-allow-ips="*"

```


**Tool Call: python3 /home/allisone/.codex/plugins/cache/claude-code-skills/engineering-advanced-skills/2.14.22/skills/codebase-onboarding/scripts/codebase_analyzer.py ..**
Status: Completed

Terminal:
```
Codebase Onboarding Summary
Root: /home/allisone/Projects/ArtazzenDotCom
Total files: 11563

Languages detected
- Python: 3931
- C: 95
- TypeScript: 64
- C/C++: 61
- JavaScript: 60
- Shell: 43
- C++: 15
- Ruby: 3
- C#: 2
- Go: 2
- Java: 2
- SQL: 1

Key config files
- pyproject.toml
- requirements.txt
- .github/workflows

Largest files
- .venv2/lib/python3.13/site-packages/playwright/driver/node: 120.7MB
- .venv2/lib/python3.13/site-packages/6ec57f84c680d3a3778b__mypyc.cpython-313-x86_64-linux-gnu.so: 35.6MB
- .venv2/bin/python3.13: 30.1MB
- .venv2/bin/python3: 30.1MB
- .venv2/bin/python: 30.1MB
- .venv2/bin/ruff: 23.4MB
- .venv2/lib/python3.13/site-packages/uvloop/loop.cpython-313-x86_64-linux-gnu.so: 15.3MB
- Static/images/IMG_7736 copy.jpeg: 5.1MB
- Static/images/IMG_7736.jpeg: 5.1MB
- .venv2/lib/python3.13/site-packages/pillow.libs/libavif-8a7f9d56.so.16.4.2: 5.0MB

Directory structure
  AGENTS.md
  BRANCHING_STRATEGY.md
  CHANGELOG.md
  CLAUDE.md
  CollectionsRegistry.schema.json
  DESIGN.md
  GEMINI.md
  ImageSidecar.schema.json
  LICENSE
  PLAN.md
  .agent-harness/
    plan.json
    state.json
  .claude/
    settings.json
    settings.local.json
    agents/
      claude-md-guardian.md
    commands/
    hooks/
      pre-commit.sh
      pretooluse-pr-review-nudge.sh
    skills/
    worktrees/
  .design-sync/
    NOTES.md
    config.json
  .gemini/
    skills/
  .gemstack/
    browse.json
    qa-reports/
  .github/
    copilot-instructions.md
    dependabot.yml
    wai-docbot.yml
    instructions/
      code-review.instructions.md
    workflows/
      auto-merge-dependabot.yml
      ci.yml
      release-gate.yml
      release.yml
  .gstack/
    browse-audit.jsonl
    browse-console.log
    browse-daemon.log
    browse-network.log
    claude-available.json
    tmp/
  .idea/
    ArtazzzenDotCom.iml
    markdown.xml
    misc.xml
    modules.xml
    vcs.xml
    webResources.xml
    inspectionProfiles/
      Project_Default.xml
      profiles_settings.xml
  .mypy_cache/
    CACHEDIR.TAG
    3.11/
      cache.0.db
      cache.1.db
      cache.10.db
      cache.11.db
      cache.12.db
      cache.13.db
      cache.14.db
      cache.15.db
      cache.2.db
      cache.3.db
    3.13/
      cache.0.db
      cache.1.db
      cache.10.db
      cache.11.db
      cache.12.db
      cache.13.db
      cache.14.db
      cache.15.db
      cache.2.db
      cache.3.db
  .pytest_cache/
    CACHEDIR.TAG
    README.md
    v/
  .ruff_cache/
    CACHEDIR.TAG
    0.16.3/
      1038916313197990481
      10556111325793563290
      10727579337486826594
      11039566119442499724
      1104277787858972498
      11092042366165156744
      11243785425497114387
      11456139850559528594
      12471490982416163487
      13026296395767795560
    0.17.4/
      14174585489624719994
  .venv2/
    pyvenv.cfg
    bin/
      Activate.ps1
      activate
      activate.csh
      activate.fish
      agent-detector
      bandit
      bandit-baseline
      bandit-config-generator
      black
      blackd
    include/
    lib/
    share/
  Static/
    images_manifest.json
    css/
      styles.css
    images/
      APEX-XO-21OCT2025- - 53.JPG
      APEX-XO-21OCT2025- - 53.json
      APEX-XO-21OCT2025- - 54.JPG
      APEX-XO-21OCT2025- - 54.json
      APEX-XO-21OCT2025- - 55.JPG
      APEX-XO-21OCT2025- - 55.json
      APEX-XO-21OCT2025- - 56.JPG
      APEX-XO-21OCT2025- - 56.json
      APEX-XO-21OCT2025- - 57.JPG
      APEX-XO-21OCT2025- - 57.json
  ai_config/
    README.md
    models.json
    models.schema.json
  app/
    __init__.py
    ai_metadata.py
    config.py
    curation.py
    factory.py
    media.py
    routes_admin.py
    routes_public.py
    security.py
    seo.py
  artazzen-design-system/
    README.md
    project/
      DESIGN.md
      GEMINI.md
      README.md
      SKILL.md
      colors_and_type.css
  claude-skills/
    CHANGELOG.md
    CLAUDE.md
    CODE_OF_CONDUCT.md
    CONTRIBUTING.md
    CONVENTIONS.md
    GEMINI.md
    INSTALLATION.md
    LICENSE
    README.md
    SECURITY.md
    .claude/
      settings.json
    .claude-plugin/
      marketplace.json
    .codex/
      skills-index.json
    .codex-plugin/
      plugin.json
    .gemini/
      skills-index.json
    .github/
      AUTOMATION_SETUP.md
      AUTOMATION_TEST.md
      FUNDING.yml
      PULL_REQUEST_TEMPLATE.md
      WORKFLOW_KILLSWITCH
      branch-protection-config.json
      commit-template.txt
    .hermes/
    .vibe/
    agents/
      CLAUDE.md
    assets/
      icon.png
    audit/
    business-growth/
      CLAUDE.md
    business-operations/
      CLAUDE.md
      README.md
    c-level-advisor/
      CLAUDE.md

```


**Tool Call: for py in ../.venv/bin/python ../.venv2/bin/python python3; do "$py" -c 'import sys,importlib.metadata as m; print(sys.executable,m.version("md4a-fastapi"))' 2>/dev/null; done**
Status: Failed

Terminal:
```
/home/allisone/Projects/ArtazzenDotCom/scripts/../.venv/bin/python 0.1.0
/home/allisone/Projects/ArtazzenDotCom/scripts/../.venv2/bin/python 0.2.0

```


**Tool Call: ../.venv2/bin/python -B - <<'PY'
import asyncio, subprocess, sys, tempfile
from pathlib import Path
import httpx
import md4a_snapshot as snapshot
with tempfile.TemporaryDirectory() as folder:
    root = Path(folder)
    cmd = [sys.executable, '-B', 'md4a_snapshot.py', '-o', folder, '../Readme.md']
    subprocess.run(cmd, check=True)
    assert (root / 'Readme.md').read_text() == Path('../Readme.md').read_text()
    assert subprocess.run([*cmd, str(root / 'missing.md')]).returncode == 1
    assert (root / 'Readme-2.md').exists()
    page = root / 'page.html'
    page.write_text('<html><body><h1>Snapshot example</h1></body></html>')
    async def check():
        app = snapshot.create_app({'page.html': (page,'text/html')},5000000)
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),base_url='http://localhost') as client:
            for kind in ('text/html','text/markdown'):
                res = await client.get('/page.html', headers={'Accept':kind})
                print(res.status_code,res.headers.get('content-type'),repr(res.text[:100]))
                assert res.status_code == 200 and kind in res.headers['content-type'] and 'Snapshot example' in res.text
    asyncio.run(check())
PY**
Status: In Progress

Terminal:
```
Saved /tmp/tmpdypz144k/Readme.md
md4a-snapshot: /tmp/tmpdypz144k/missing.md: [Errno 2] No such file or directory: '/tmp/tmpdypz144k/missing.md'
Saved /tmp/tmpdypz144k/Readme-2.md



```


## Assistant

<thinking>


**Escalating test timeout**
</thinking>

**Tool Call: timeout 12 ../.venv2/bin/python -Bu - <<'PY'
import tempfile
from pathlib import Path
from fastapi.testclient import TestClient
from md4a_snapshot import create_app
with tempfile.TemporaryDirectory() as folder:
    page = Path(folder) / 'page.html'
    page.write_text('<html><body><h1>Snapshot example</h1></body></html>')
    with TestClient(create_app({'page.html': (page, 'text/html')}, 5000000)) as client:
        for kind in ('text/html', 'text/markdown'):
            r = client.get('/page.html', headers={'Accept': kind})
            print(r.status_code, r.headers['content-type'], r.text)
            assert r.status_code == 200 and kind in r.headers['content-type'] and 'Snapshot example' in r.text
PY**
Status: Completed

Terminal:
```
/home/allisone/Projects/ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
  from starlette.testclient import TestClient as TestClient  # noqa
200 text/html; charset=utf-8 <html><body><h1>Snapshot example</h1></body></html>
200 text/markdown; charset=utf-8 # Snapshot example

```


**Tool Call: Guardian Review**
Status: Completed

Status: Approved
Action: exec /bin/zsh -lc "timeout 12 ../.venv2/bin/python -Bu - <<'PY'
import tempfile
from pathlib import Path
from fastapi.testclient import TestClient
from md4a_snapshot import create_app
with tempfile.TemporaryDirectory() as folder:
    page = Path(folder) / 'page.html'
    page.write_text('<html><body><h1>Snapshot example</h1></body></html>')
    with TestClient(create_app({'page.html': (page, 'text/html')}, 5000000)) as client:
        for kind in ('text/html', 'text/markdown'):
            r = client.get('/page.html', headers={'Accept': kind})
            print(r.status_code, r.headers['content-type'], r.text)
            assert r.status_code == 200 and kind in r.headers['content-type'] and 'Snapshot example' in r.text
PY"
Risk: low
Authorization: high
Rationale: This is a bounded local test using temporary files and an in-process FastAPI client, with no network, credential access, destructive changes, or persistent side effects.

**Tool Call: ps -eo pid,ppid,args | rg '[.]venv2/bin/python -B -$'**
Status: Failed

Terminal:
```

```


## Assistant

`md4a_snapshot.py` is a standalone CLI for saving a page and inspecting what a Markdown client sees. Artazzen’s gallery runs through `main:app`. The CLI creates its own FastAPI app and serves files saved during that run, so you can use it without starting the gallery or configuring admin credentials. [Gallery entry point](/home/allisone/Projects/ArtazzenDotCom/Procfile:1) · [Snapshot app](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:129)

### First run

From your current `scripts/` directory, run the following. This checkout’s `.venv2` has the expected `md4a-fastapi` 0.2.0. The `.venv` environment has 0.1.0.

```sh
../.venv2/bin/python md4a_snapshot.py -o /tmp/artazzen-snapshots ../Readme.md
```

A Markdown-only batch prints `Saved …` and exits. To see HTML conversion, use a small local page and leave the command running.

```sh
printf '<h1>Gallery preview</h1>\n' > /tmp/gallery-preview.html
../.venv2/bin/python md4a_snapshot.py -o /tmp/artazzen-snapshots --port 8001 /tmp/gallery-preview.html
```

From another terminal, request the `Serving /…` path printed by the CLI. On the first run, this returns `# Gallery preview`.

```sh
curl -H 'Accept: text/markdown' http://127.0.0.1:8001/gallery-preview.html
```

### Where to read the code

| If you want to understand… | Start here |
|---|---|
| **Which inputs work** | `load_source()` reads local UTF-8 HTML or Markdown. For a URL, it asks for native Markdown first. An HTTP 406 or a result without Markdown triggers an HTML request. [Source loading](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:76) |
| **What happens on redirects** | `fetch_html()` validates each destination and bounds the response size while streaming. It uses private md4a routing APIs, which makes this the first place to check when upgrading the pinned dependency. [HTML fallback](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:34) |
| **Why filenames change on repeat runs** | `save_snapshot()` opens each output file in exclusive-create mode. If `page.html` exists, the next copy becomes `page-2.html`. [File creation](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:113) |
| **Why a batch saved files but never started serving** | `collect()` processes each source and reports input errors to stderr. `main()` exits 1 if any source failed. A fully successful batch containing HTML serves every file saved in that batch. [Collection loop](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:150) · [Server startup](/home/allisone/Projects/ArtazzenDotCom/scripts/md4a_snapshot.py:198) |

I verified local Markdown copying, duplicate naming, and exit status 1 for a batch with a missing file. I also verified with FastAPI’s in-process test client that the same HTML snapshot returned HTML for `Accept: text/html` and a Markdown heading for `Accept: text/markdown`. The remote-fetch walkthrough is based on source inspection.

## User

right now the md4a_snapshot saves the target and serves it from <host>/index.html ... when  i run the cmd again with the same source, say after stopping the server, it re-saves the source - and since inded.html already exists, it saves it too index-2.html -- this naming fallback beahviour is great, but my intention is for the program to save the source file too a dir it creates for each source/domain and then by default serve the html/md from the <host>/{dir_name}/ path directly (if there's more then one hrml file in a dir_name, then index.* should take precedence as the routes root content... this small upgrade will require some additional options and clairfilying questions of course... by default each https://domain/ | ..subdomain.domain... | <base-domain-path>/{path}/ -- get its own folder/route... any 'pull' that adds a <host-path/dir-name>/<file>.ext - should add that file to the existing dir/route and if the file exists alredy, then the -2 naming should apply by default... these defaults should be added as options that can set specific alternatives - i.e. verbose mode, interactiive mode, --{no [force] ]overwrite-dupilcates --quiet/verbose (--[no]-confirm) , new route for a specifc source... adding a new folder and route for a source that would otherwise add to an exisiting folder/duplicate or just to specify the name... --root-save-dir --root-serve-from-dir (by default is the same as root save dir) - a mode for all files make a new dir/route and mode for all sources saves to -root-save-dir -- this last option 'all sources saved to --root-save-dir' would cause the app to essentially work as it does now, one route <host>/ followed by  <filename>.ext -- although the added options would offer ways to customise the programs behaviour in the one dir/route mode as well.. /$engineering-skills:engineering-skills

## Assistant

I’ll check the current CLI, tests, and requested skill, then map the folder and route rules against a few concrete URLs.

**Tool Call: pwd && git status --short --branch**
Status: Completed

Terminal:
```
/home/allisone/Projects/ArtazzenDotCom/scripts
## feat/seed-pr-env-from-bucket...origin/feat/seed-pr-env-from-bucket
 M ../.env.example
 M ../Readme.md
 M ../requirements.txt
 M seed-env-images.sh
 M seed_images.py
 M ../tests/test_main.py
?? ../md4a-snapshots/
?? count_tokens.py
?? md4a_snapshot.py
?? ../temp_html.out
?? ../temp_md4a.out
?? ../temp_pin_html.out
?? ../temp_pin_md4a.out

```


**Tool Call: Search for 'md4a_snapshot|ArtazzenDotCom' in MEMORY.md**
Status: Failed

```json
{
  "exit_code": 1
}
```

**Tool Call: cat md4a_snapshot.py && rg --files .. | rg 'AGENTS.md|test_md4a|md4a' | head -60**
Status: Completed

Terminal:
```
"""Fetch and serve page snapshots with md4a-fastapi[server]==0.2.0."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import httpx
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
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


async def load_source(
    probe: MarkdownForAgentsClient, source: str
) -> tuple[str, str, str]:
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

        name = unquote(urlsplit(url).path.rsplit("/", 1)[-1])
        name = name.replace("/", "_").replace("\\", "_")
        name = "".join(char for char in name if char.isprintable()).strip(". ")
        kind = MARKDOWN_TYPE if kind == MARKDOWN_TYPE else "text/html"
        suffix = ".md" if kind == MARKDOWN_TYPE else ".html"
        name = name or "index"
        if LOCAL_TYPES.get(Path(name).suffix.lower()) != kind:
            name += suffix
        return name, kind, content

    path = Path(source).expanduser()
    kind = LOCAL_TYPES.get(path.suffix.lower())
    if kind is None:
        raise ValueError("expected an HTTP(S) URL, an HTML file, or a Markdown file")
    with path.open("rb") as stream:
        data = stream.read(probe.max_bytes + 1)
    if len(data) > probe.max_bytes:
        raise ValueError(f"file exceeds {probe.max_bytes} bytes")
    return path.name, kind, data.decode("utf-8-sig")


def save_snapshot(folder: Path, name: str, content: str) -> Path:
    path = Path(name)
    index = 1
    while True:
        target = folder / name
        try:
            stream = target.open("x", encoding="utf-8")
        except FileExistsError:
            index += 1
            name = f"{path.stem}-{index}{path.suffix}"
            continue
        with stream:
            stream.write(content)
        return target


def create_app(snapshots: dict[str, tuple[Path, str]], max_bytes: int) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    add_md4a(app, max_html_bytes=max_bytes, cache_responses=False)

    @app.api_route("/{name}", methods=["GET", "HEAD"])
    async def snapshot(name: str) -> FileResponse:
        if name not in snapshots:
            raise HTTPException(status_code=404)
        path, kind = snapshots[name]
        return FileResponse(
            path,
            media_type=f"{kind}; charset=utf-8",
            headers={
                "Content-Security-Policy": "sandbox; default-src 'none'; style-src 'unsafe-inline'",
                "X-Content-Type-Options": "nosniff",
            },
        )

    return app


async def collect(
    args: argparse.Namespace,
) -> tuple[dict[str, tuple[Path, str]], bool]:
    hosts = args.allowed_host or os.getenv("MD4A_ALLOWED_HOSTS", "").split(",")
    probe = MarkdownForAgentsClient(
        allowed_hosts={host.strip() for host in hosts if host.strip()} or None,
        allow_private_addresses=args.allow_private_addresses,
        timeout=args.timeout,
        max_bytes=args.max_bytes,
    )
    saved: dict[str, tuple[Path, str]] = {}
    failed = False
    for source in args.sources:
        try:
            name, kind, content = await load_source(probe, source)
            if len(content.encode("utf-8")) > probe.max_bytes:
                raise ValueError(f"UTF-8 snapshot exceeds {probe.max_bytes} bytes")
            path = save_snapshot(args.output_dir, name, content)
        except (OSError, ValueError, httpx.HTTPError, httpx.InvalidURL) as exc:
            print(f"md4a-snapshot: {source}: {exc}", file=sys.stderr)
            failed = True
            continue
        saved[path.name] = (path.resolve(), kind)
        print(f"Saved {path}", flush=True)
    return saved, failed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Save HTML and Markdown snapshots. Serve them if any source is HTML."
    )
    parser.add_argument("sources", nargs="+", metavar="URL_OR_FILE")
    parser.add_argument("-o", "--output-dir", type=Path, default=Path("md4a-snapshots"))
    parser.add_argument("--host", default="127.0.0.1", help="server bind address")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--allowed-host", action="append", metavar="HOST")
    parser.add_argument("--allow-private-addresses", action="store_true")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--max-bytes", type=int, default=5_000_000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535 or args.timeout <= 0 or args.max_bytes <= 0:
        parser.error("port must be 1–65535, and timeout and max-bytes must be positive")
    try:
        args.output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"md4a-snapshot: {exc}", file=sys.stderr)
        return 1

    saved, failed = asyncio.run(collect(args))
    if failed:
        return 1
    if any(kind == "text/html" for _, kind in saved.values()):
        for name in saved:
            print(f"Serving /{quote(name)}", flush=True)
        uvicorn.run(create_app(saved, args.max_bytes), host=args.host, port=args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
../temp_md4a.out
../temp_pin_md4a.out
../md4a-snapshots/index-2.html
../md4a-snapshots/index.html
../scripts/md4a_snapshot.py
../AGENTS.md

```


**Tool Call: Search for 'md4a_snapshot|Markdown snapshots' in ..**
Status: Completed

../scripts/md4a_snapshot.py:179:        description="Save HTML and Markdown snapshots. Serve them if any source is HTML."
../Readme.md:167:## Markdown snapshots
../Readme.md:174:python scripts/md4a_snapshot.py --output-dir snapshots --host 127.0.0.1 --port 8000 \


**Tool Call: "rg --files --hidden -g 'SKILL.md' /home/allisone/.codex/plugins/cache /home/allisone/.agents/skills | rg '/engineering-skills/(engineering-skills/|["'^/]+/skills/engineering-skills/|skills/engineering-skills/)?SKILL.md$'"'"**
Status: Completed

Terminal:
```
/home/allisone/.codex/plugins/cache/claude-code-skills/engineering-skills/2.14.11/skills/engineering-skills/SKILL.md
/home/allisone/.codex/plugins/cache/claude-cowork/engineering-skills/2.9.0/skills/engineering-skills/SKILL.md

```


## Assistant

I found the engineering-skills package and will use it for the CLI changes. Two choices affect everyday use: how extensionless URLs map to folders, and whether Markdown-only pulls start the server.

Should an extensionless URL like example.com/guide get its own /example.com/guide/ route, just like example.com/guide/?
- Yes, treat both as a directory
- Only a trailing slash denotes a directory

Should a successful Markdown-only pull also start the server by default?
- Serve HTML and Markdown by default
- Keep Markdown-only batches save-and-exit

## Input Requested

Codex keeps working while you answer. An answer sent after it finishes is not delivered.

**Tool Call: cat /home/allisone/.codex/plugins/cache/claude-code-skills/engineering-skills/2.14.11/skills/engineering-skills/SKILL.md && sed -n '160,200p' ../Readme.md && ls ../tests**
Status: Completed

Terminal:
```
---
name: "engineering-skills"
description: "Find which engineering skill fits a task: architecture, frontend, backend, QA, DevOps, security, AI/ML, data, cloud. Use whenever the user is unsure which skill to use; load only that one."
license: MIT
metadata:
  version: 2.9.0
  author: Alireza Rezvani
  tags:
    - engineering
    - frontend
    - backend
    - devops
    - security
    - ai-ml
    - data-engineering
  agents:
    - claude-code
    - codex-cli
    - openclaw
---

# Engineering Team Skills

32 production-ready engineering skills organized into core engineering, security, AI/ML/Data, and specialized tools.

## Quick Start

### Claude Code
```
/read engineering-team/skills/senior-fullstack/SKILL.md
```

### Codex CLI
```bash
npx agent-skills-cli add alirezarezvani/claude-skills/engineering-team
```

## Skills Overview

### Core Engineering (13 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Senior Architect | `senior-architect/` | System design, architecture patterns |
| Senior Frontend | `senior-frontend/` | React, Next.js, TypeScript, Tailwind |
| Senior Backend | `senior-backend/` | API design, database optimization |
| Senior Fullstack | `senior-fullstack/` | Project scaffolding, code quality |
| Senior QA | `senior-qa/` | Test generation, coverage analysis |
| Senior DevOps | `senior-devops/` | CI/CD, infrastructure, containers |
| Senior SecOps | `senior-secops/` | Security operations, vulnerability management |
| Code Reviewer | `code-reviewer/` | PR review, code quality analysis |
| Senior Security | `senior-security/` | Threat modeling, STRIDE, penetration testing |
| AWS Solution Architect | `aws-solution-architect/` | Serverless, CloudFormation, cost optimization |
| MS365 Tenant Manager | `ms365-tenant-manager/` | Microsoft 365 administration |
| TDD Guide | `tdd-guide/` | Test-driven development workflows |
| Tech Stack Evaluator | `tech-stack-evaluator/` | Technology comparison, TCO analysis |

### AI/ML/Data (5 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Senior Data Scientist | `senior-data-scientist/` | Statistical modeling, experimentation |
| Senior Data Engineer | `senior-data-engineer/` | Pipelines, ETL, data quality |
| Senior ML Engineer | `senior-ml-engineer/` | Model deployment, MLOps, LLM integration |
| Senior Prompt Engineer | `senior-prompt-engineer/` | Prompt optimization, RAG, agents |
| Senior Computer Vision | `senior-computer-vision/` | Object detection, segmentation |

### Specialized Tools (5 skills)

| Skill | Folder | Focus |
|-------|--------|-------|
| Playwright Pro | `playwright-pro/` | E2E testing (9 sub-skills) |
| Self-Improving Agent | `self-improving-agent/` | Memory curation (5 sub-skills) |
| Stripe Integration | `stripe-integration-expert/` | Payment integration, webhooks |
| Incident Commander | `incident-commander/` | Incident response workflows |
| Email Template Builder | `email-template-builder/` | HTML email generation |

## Python Tools

30+ scripts, all stdlib-only. Run directly:

```bash
python3 <skill>/scripts/<tool>.py --help
```

No pip install needed. Scripts include embedded samples for demo mode.

## Rules

- Load only the specific skill SKILL.md you need — don't bulk-load all 32
- Use Python tools for analysis and scaffolding, not manual judgment
- Check CLAUDE.md for tool usage examples and workflows
curl http://127.0.0.1:8000/admin/config

# Branch management
bash scripts/ahead-behind.sh                 # Branch divergence vs default
bash scripts/ahead-behind.sh --base dev      # Branch divergence vs dev
```

## Markdown snapshots

Run the standalone wrapper from the repository root in an environment with
`md4a-fastapi[server]==0.2.0` installed.

```sh
python -m pip install 'md4a-fastapi[server]==0.2.0'
python scripts/md4a_snapshot.py --output-dir snapshots --host 127.0.0.1 --port 8000 \
  https://example.com/ ./page.html ./notes.md
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/page.html
```

The wrapper probes URLs for native Markdown first. For a non-Markdown response
or HTTP 406, it requests HTML and saves the result locally. Local inputs accept
UTF-8 HTML and Markdown files. Each saved file gets its own name, with a numeric
suffix if the output directory already contains that name.

A successful Markdown-only batch saves the files and exits 0. If the batch
includes HTML, the server makes each saved file available at its filename until
you stop it. Markdown requests convert the saved HTML through md4a middleware.
Browser requests get the local HTML snapshot in a sandbox with scripts and
external assets disabled. A batch with input errors saves the successful
files and exits 1 before starting the server.

To listen on all interfaces, pass `--host 0.0.0.0` and use the machine's
address in client requests. For URL inputs, `--allowed-host` can be repeated
and `--allow-private-addresses` enables fetching from private origins.

## Development Notes

- Application code lives in the `app/` package; `main.py` is a thin entrypoint/shim. New code goes in the module that owns its layer.
- Follow PEP 8 with type hints and `logging.getLogger(__name__)`.
- Keep handlers asynchronous and avoid blocking I/O on request paths.
- `Static/` is capital-S everywhere; FastAPI mounts it at `/static`.
__pycache__
test_main.py

```


## Assistant

I’ll use the Senior Backend skill for the filesystem and FastAPI changes. I’ll keep `-o` and `--output-dir` as aliases and test the restart case with snapshots from two separate pulls.

**Tool Call: cat /home/allisone/.codex/plugins/cache/claude-code-skills/engineering-skills/2.14.11/skills/senior-backend/SKILL.md | head -160 && rg -n 'python|pytest|ruff|black' ../pyproject.toml && ls -a ../md4a-snapshots**
Status: Completed

Terminal:
```
---
name: "senior-backend"
description: "Build and fix backend services: REST or GraphQL APIs, auth, microservices, PostgreSQL queries, migrations and load tests. Use whenever the user's API is slow or broken, needs login or auth added, a schema change, or a new endpoint or service scaffolded."
---

# Senior Backend Engineer

Backend development patterns, API design, database optimization, and security practices.

---

## Quick Start

```bash
# Generate API routes from OpenAPI spec
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/

# Analyze database schema and generate migrations
python scripts/database_migration_tool.py --connection postgres://localhost/mydb --analyze

# Load test an API endpoint
python scripts/api_load_tester.py https://api.example.com/users --concurrency 50 --duration 30
```

---

## Tools Overview

### 1. API Scaffolder

Generates API route handlers, middleware, and OpenAPI specifications from schema definitions.

**Input:** OpenAPI spec (YAML/JSON) or database schema
**Output:** Route handlers, validation middleware, TypeScript types

**Usage:**
```bash
# Generate Express routes from OpenAPI spec
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/
# Output: Generated 12 route handlers, validation middleware, and TypeScript types

# Generate from database schema
python scripts/api_scaffolder.py --from-db postgres://localhost/mydb --output src/routes/

# Generate OpenAPI spec from existing routes
python scripts/api_scaffolder.py src/routes/ --generate-spec --output openapi.yaml
```

**Supported Frameworks:**
- Express.js (`--framework express`)
- Fastify (`--framework fastify`)
- Koa (`--framework koa`)

---

### 2. Database Migration Tool

Analyzes database schemas, detects changes, and generates migration files with rollback support.

**Input:** Database connection string or schema files
**Output:** Migration files, schema diff report, optimization suggestions

**Usage:**
```bash
# Analyze current schema and suggest optimizations
python scripts/database_migration_tool.py --connection postgres://localhost/mydb --analyze
# Output: Missing indexes, N+1 query risks, and suggested migration files

# Generate migration from schema diff
python scripts/database_migration_tool.py --connection postgres://localhost/mydb \
  --compare schema/v2.sql --output migrations/

# Dry-run a migration
python scripts/database_migration_tool.py --connection postgres://localhost/mydb \
  --migrate migrations/20240115_add_user_indexes.sql --dry-run
```

---

### 3. API Load Tester

Performs HTTP load testing with configurable concurrency, measuring latency percentiles and throughput.

**Input:** API endpoint URL and test configuration
**Output:** Performance report with latency distribution, error rates, throughput metrics

**Usage:**
```bash
# Basic load test
python scripts/api_load_tester.py https://api.example.com/users --concurrency 50 --duration 30
# Output: Throughput (req/sec), latency percentiles (P50/P95/P99), error counts, and scaling recommendations

# Test with custom headers and body
python scripts/api_load_tester.py https://api.example.com/orders \
  --method POST \
  --header "Authorization: Bearer token123" \
  --body '{"product_id": 1, "quantity": 2}' \
  --concurrency 100 \
  --duration 60

# Compare two endpoints
python scripts/api_load_tester.py https://api.example.com/v1/users https://api.example.com/v2/users \
  --compare --concurrency 50 --duration 30
```

---

## Backend Development Workflows

### API Design Workflow

Use when designing a new API or refactoring existing endpoints.

**Step 1: Define resources and operations**
```yaml
# openapi.yaml
openapi: 3.0.3
info:
  title: User Service API
  version: 1.0.0
paths:
  /users:
    get:
      summary: List users
      parameters:
        - name: "limit"
          in: query
          schema:
            type: integer
            default: 20
    post:
      summary: Create user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateUser'
```

**Step 2: Generate route scaffolding**
```bash
python scripts/api_scaffolder.py openapi.yaml --framework express --output src/routes/
```

**Step 3: Implement business logic**
```typescript
// src/routes/users.ts (generated, then customized)
export const createUser = async (req: Request, res: Response) => {
  const { email, name } = req.body;

  // Add business logic
  const user = await userService.create({ email, name });

  res.status(201).json(user);
};
```

**Step 4: Add validation middleware**
```bash
4:requires-python = ">=3.11"
6:[tool.ruff]
10:[tool.ruff.lint]
13:[tool.black]
.
..
index-2.html
index.html

```


## Assistant

<thinking>


**Defining route options**

**Implementing dynamic serving**
</thinking>

**Tool Call: rg -n 'suffix|endswith|scope\["path"\]|content-type|text/html' ../.venv2/lib/python*/site-packages/md4a/middleware.py | head -60 && cat ../pyproject.toml && cat ../pytest.ini && cat ../requirements.txt | head -60**
Status: Completed

Terminal:
```
42:            if media_type(headers.get("content-type", "")) in NEGOTIATED_MEDIA_TYPES:
54:    return declared_charset(headers.get("content-type", ""))
125:        key = scope.get("raw_path", scope["path"].encode()).decode()
157:                media_type = response_headers.get("content-type", "").partition(";")[0].lower()
160:                    or (self.convert_html and media_type == "text/html")
263:        headers["content-type"] = MARKDOWN_CONTENT_TYPE
[project]
name = "artazzen"
version = "0.4.0"
requires-python = ">=3.11"

[tool.ruff]
target-version = "py311"
extend-exclude = [".claude/skills"]

[tool.ruff.lint]
ignore = ["B008", "BLE001", "EXE001"]

[tool.black]
extend-exclude = '.claude/skills'
[pytest]
pythonpath = .
asyncio_mode = auto
annotated-types==0.8.0
anyio==4.16.0
ast-serialize==0.12.1
attrs==26.1.0
bandit==1.9.4
black==26.10.1
certifi==2026.10.23
click==8.5.0
coverage==7.17.3
dnspython==2.9.2
email-validator==2.3.0
fastapi==0.162.6
fastapi-cli==0.0.33
fastapi-cloud-cli==0.28.0
greenlet==3.5.6
h11==0.16.0
httpcore==1.0.9
httptools==0.9.0
httpx==0.28.1
idna==3.20
iniconfig==2.3.1
itsdangerous==2.2.0
jinja2==3.1.6
jsonschema==4.26.0
jsonschema-specifications==2025.9.1
librt==0.16.0
markdown-it-py==4.3.0
markupsafe==3.0.4
mdurl==0.1.2
mypy==2.4.1
mypy-extensions==1.2.0
orjson==3.13.0
packaging==26.3
pathspec==1.1.1
pillow==13.0.0
platformdirs==4.14.5
playwright==1.63.0
pluggy==1.7.0
pydantic==2.14.0
pydantic-extra-types==2.11.1
pydantic-settings==2.16.3
pyee==13.0.1
pygments==2.21.0
pytest==9.1.1
pytest-asyncio==1.5.0
pytest-cov==7.1.0
python-dotenv==1.2.4
python-multipart==0.0.32
pytokens==0.4.1
pyyaml==6.0.3
referencing==0.37.0
rich==15.0.0
rich-toolkit==0.20.6
rignore==0.8.1
rpds-py==2026.9.1
ruff==0.17.4
sentry-sdk==2.74.0
shellingham==1.5.4
sniffio==1.3.1
starlette==1.10.0

```


## Assistant

<thinking>


**Planning serve/route options**
</thinking>

**Tool Call: python3 - <<'PY'
from pathlib import Path
p=Path('md4a_snapshot.py')
s=p.read_text().replace('import sys\n','import sys\nimport tempfile\nfrom dataclasses import dataclass\nfrom itertools import count\n')
start=s.index('async def load_source')
s=s[:start]+'''@dataclass(frozen=True)
class Snapshot:
    folder: Path
    name: str
    kind: str
    content: str


def component(value: str) -> str:
    if not value or value.startswith(".") or any(
        c in "/\\\\" or not c.isprintable() for c in value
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
    name = "index" if directory else parts.pop()
    kind = MARKDOWN_TYPE if kind == MARKDOWN_TYPE else "text/html"
    if LOCAL_TYPES.get(Path(name).suffix.lower()) != kind:
        name += ".md" if kind == MARKDOWN_TYPE else ".html"
    return Snapshot(Path(host, *parts), name, kind, content)


'''+s[start:]
s=s.replace(') -> tuple[str, str, str]:\n    if urlsplit(source)',') -> Snapshot:\n    if urlsplit(source)')
start=s.index('        name = unquote(urlsplit(url)')
end=s.index('    path = Path(source)',start)
s=s[:start]+'        return remote_snapshot(url, kind, content)\n\n'+s[end:]
s=s[:s.index('    return path.name, kind')]+'''    return Snapshot(Path(component(path.stem)), component(path.name), kind, data.decode("utf-8-sig"))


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


def save_snapshot(folder: Path, name: str, content: str, overwrite: bool = False) -> Path:
    target = folder / component(name)
    # Publish only complete files, including when multiple pulls race for a name.
    with tempfile.NamedTemporaryFile(dir=folder, prefix=".snapshot-", delete=False) as tmp:
        staged = Path(tmp.name)
    try:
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
    finally:
        staged.unlink(missing_ok=True)


def snapshot_file(path: Path) -> bool:
    return (not path.name.startswith(".") and not path.is_symlink()
            and path.suffix.lower() in LOCAL_TYPES and path.is_file())


INDEX_NAMES = ("index.html", "index.htm", "index.xhtml", "index.md", "index.markdown")


def index_order(path: Path) -> tuple[int, str, str]:
    name = path.name.lower()
    priority = INDEX_NAMES.index(name) if name in INDEX_NAMES else len(INDEX_NAMES)
    return priority, name, path.name


def create_app(root: Path, max_bytes: int) -> FastAPI:
    app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
    add_md4a(app, max_html_bytes=max_bytes, cache_responses=False)

    @app.api_route("/{name:path}", methods=["GET", "HEAD"])
    def snapshot(name: str):
        path = root
        for part in name.rstrip("/").split("/") if name.rstrip("/") else ():
            try:
                path = path / component(part)
            except ValueError:
                raise HTTPException(status_code=404) from None
            if path.is_symlink():
                raise HTTPException(status_code=404)
        if path.is_dir():
            if name and not name.endswith("/"):
                from fastapi.responses import RedirectResponse
                return RedirectResponse("/" + quote(name) + "/")
            chosen = min((p for p in path.iterdir() if snapshot_file(p)), key=index_order, default=None)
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
'''
p.write_text(s.replace('from fastapi.responses import FileResponse','from fastapi.responses import FileResponse, RedirectResponse').replace('                from fastapi.responses import RedirectResponse\n',''))
PY**
Status: Completed

Terminal:
```

```


## Assistant

<thinking>


**Checking flat filename behavior**
</thinking>

**Tool Call: cat >> md4a_snapshot.py <<'PY'


def prompt(message: str) -> str:
    try:
        return input(message).strip()
    except EOFError:
        raise ValueError("prompt requires input; use non-interactive options for automation") from None


def destination(args: argparse.Namespace, source: str, item: Snapshot) -> tuple[Path, bool]:
    route = item.folder
    fresh = args.layout == "per-source"
    if args.layout == "flat":
        route = Path()
    elif fresh and not item.name.startswith("index.") and route.name != Path(item.name).stem:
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
            if args.confirm:
                policy = "replace duplicates" if args.overwrite_duplicates else "number duplicates"
                if fresh:
                    policy += ", create a new folder"
                proposed = args.root_save_dir / route / item.name
                if prompt(f"Save {proposed} ({policy})? [y/N] ").lower() not in {"y", "yes"}:
                    continue
            folder = make_folder(args.root_save_dir, route, fresh)
            path = save_snapshot(folder, item.name, item.content, args.overwrite_duplicates)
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
    parser.add_argument("-o", "--output-dir", "--root-save-dir", dest="root_save_dir",
                        type=Path, default=Path("md4a-snapshots"), help="snapshot destination (default: md4a-snapshots)")
    parser.add_argument("--root-serve-from-dir", type=Path, help="existing tree to serve (default: save directory)")
    parser.add_argument("--layout", choices=("grouped", "per-source", "flat"), default="grouped",
                        help="group by domain/path (default), allocate a fresh folder per pull, or save at the root")
    parser.add_argument("--route", action="append", nargs=2, metavar=("SOURCE", "DIR"),
                        help="save this source under a named relative route; repeatable")
    parser.add_argument("--new-route", action="append", nargs=2, metavar=("SOURCE", "DIR"),
                        help="allocate a fresh named route for this source; repeatable")
    parser.add_argument("--overwrite-duplicates", "--force-overwrite-duplicates",
                        action=argparse.BooleanOptionalAction, default=False, help="replace the original filename (default: number duplicates)")
    parser.add_argument("--interactive", "-i", action="store_true", help="prompt for each destination and confirm each save")
    parser.add_argument("--confirm", action=argparse.BooleanOptionalAction, help="confirm each save (default: interactive mode only)")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--quiet", "-q", action="store_true", help="suppress routine output")
    output.add_argument("--verbose", "-v", action="store_true", help="print source and serving details")
    parser.add_argument("--serve", action=argparse.BooleanOptionalAction,
                        help="force serving (also works without sources) or save only")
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
        args.serve = any(LOCAL_TYPES[path.suffix.lower()] == "text/html" for path in saved)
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
                    print(f"  {directory}  (file: /{quote(relative.as_posix())})", flush=True)
        uvicorn.run(create_app(root, args.max_bytes), host=args.host, port=args.port,
                    log_level="error" if args.quiet else "debug" if args.verbose else "info")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
PY
../.venv2/bin/black md4a_snapshot.py**
Status: Completed

Terminal:
```
reformatted md4a_snapshot.py

All done! ✨ 🍰 ✨
1 file reformatted.

```


## Assistant

<thinking>


**Reviewing code**
</thinking>

**Tool Call: sed -n '72,288p' md4a_snapshot.py && ls ../.venv2/bin | rg 'pytest|ruff|mypy' && head -30 ../tests/test_main.py**
Status: Completed

Terminal:
```
                    body.decode(response.encoding or "utf-8"),
                )
            finally:
                await response.aclose()
    raise ValueError("too many redirects")


@dataclass(frozen=True)
class Snapshot:
    folder: Path
    name: str
    kind: str
    content: str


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
    name = "index" if directory else parts.pop()
    kind = MARKDOWN_TYPE if kind == MARKDOWN_TYPE else "text/html"
    if LOCAL_TYPES.get(Path(name).suffix.lower()) != kind:
        name += ".md" if kind == MARKDOWN_TYPE else ".html"
    return Snapshot(Path(host, *parts), name, kind, content)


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
        Path(component(path.stem)), component(path.name), kind, data.decode("utf-8-sig")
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
    with tempfile.NamedTemporaryFile(
        dir=folder, prefix=".snapshot-", delete=False
    ) as tmp:
        staged = Path(tmp.name)
    try:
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
    finally:
        staged.unlink(missing_ok=True)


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

    @app.api_route("/{name:path}", methods=["GET", "HEAD"])
    def snapshot(name: str):
        path = root
        for part in name.rstrip("/").split("/") if name.rstrip("/") else ():
            try:
                path = path / component(part)
            except ValueError:
                raise HTTPException(status_code=404) from None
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
dmypy
mypy
mypyc
pytest
ruff
import asyncio
import base64
import io
import json
import os
import re
import time
from contextlib import suppress
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree

import jsonschema
import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from starlette.requests import Request

import main as gallery_app
from app import config
from main import ALLOWED_IMAGE_EXTENSIONS, IMAGES_DIR, app


def _basic_auth_header(username: str = "admin", password: str = "testpass") -> dict:
    """Return an Authorization header dict for HTTP Basic Auth."""
    token = base64.b64encode(f"{username}:{password}".encode()).decode()
    return {"Authorization": f"Basic {token}"}


@pytest.fixture(scope="function")

```


## Assistant

<thinking>


**Fixing save staging**
</thinking>

**Tool Call: cat ../.github/workflows/ci.yml | rg -n 'mypy|pytest|requirements' && cat ../.venv2/lib/python*/site-packages/md4a/client.py | rg -n 'allow_private|class .*Error|def fetch|accept|markdown is'**
Status: Completed

Terminal:
```
42:      - name: Install deps + mypy
43:        run: pip install -r requirements.txt mypy types-Pillow
45:      - name: mypy
46:        run: mypy main.py --ignore-missing-imports --no-strict-optional
60:        run: pip install -r requirements.txt pytest-cov
62:      - name: pytest with coverage
63:        run: pytest tests/test_main.py -q --tb=short --cov=. --cov-report=xml --cov-report=term-missing
208:        return self.markdown is not None
220:        allow_private_addresses: bool = False,
226:        self.allow_private_addresses = allow_private_addresses
270:    async def fetch(self, url: str) -> FetchResult:
278:                if self.allow_private_addresses
286:                route = {} if self.allow_private_addresses else await self._route(current_url)

```


## Assistant

<thinking>


**Refining source splitting**
</thinking>

The CLI now keeps Markdown-only pulls as save-and-exit, with `--serve` available explicitly. I’m testing that a second pull adds `index-2.html`, while the directory URL still serves the original `index.html`.

**Tool Call: cat > ../tests/test_md4a_snapshot.py <<'PY'
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

pytest.importorskip("md4a.client", reason="snapshot CLI requires md4a-fastapi[server]==0.2.0")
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
        for path in ("/", "/linked/", "/linked/note.html", "/linked.md", "/.hidden.md", "/raw.txt"):
            assert client.get(path).status_code == 404
PY
../.venv2/bin/black ../tests/test_md4a_snapshot.py && ../.venv2/bin/pytest -q ../tests/test_md4a_snapshot.py**
Status: Completed

Terminal:
```
reformatted ../tests/test_md4a_snapshot.py

All done! ✨ 🍰 ✨
1 file reformatted.
........                                                                 [100%]
=============================== warnings summary ===============================
../.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1
  /home/allisone/Projects/ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 1.48s

```


## Assistant

<thinking>


**Simplifying grouping logic**
</thinking>

<thinking>


**Keeping legacy extensionless naming**
</thinking>

**Tool Call: python3 - <<'PY'
from pathlib import Path
p=Path('md4a_snapshot.py')
s=p.read_text().replace('    kind: str\n    content: str\n','    content: str\n    flat_name: str\n')
s=s.replace('    name = "index" if directory else parts.pop()','    leaf = parts[-1] if parts and not parsed.path.endswith("/") else "index"\n    name = "index" if directory else parts.pop()')
s=s.replace('    if LOCAL_TYPES.get(Path(name).suffix.lower()) != kind:\n        name += ".md" if kind == MARKDOWN_TYPE else ".html"\n    return Snapshot(Path(host, *parts), name, kind, content)','''    def with_extension(value: str) -> str:
        if LOCAL_TYPES.get(Path(value).suffix.lower()) == kind:
            return value
        return value + (".md" if kind == MARKDOWN_TYPE else ".html")

    return Snapshot(Path(host, *parts), with_extension(name), content, with_extension(leaf))''')
s=s.replace('Path(component(path.stem)), component(path.name), kind, data.decode("utf-8-sig")','Path(component(path.stem)), component(path.name), data.decode("utf-8-sig"), path.name')
s=s.replace('            if args.confirm:\n','            name = item.name if route.parts else item.flat_name\n            if args.confirm:\n').replace(' / route / item.name',' / route / name').replace('folder, item.name, item.content','folder, name, item.content')
s=s.replace('    def snapshot(name: str):','    def snapshot(name: str) -> FileResponse | RedirectResponse:').replace('methods=["GET", "HEAD"])','methods=["GET", "HEAD"], response_model=None)')
s=s.replace('        for part in name.rstrip("/").split("/") if name.rstrip("/") else ():\n            try:\n                path = path / component(part)\n            except ValueError:\n                raise HTTPException(status_code=404) from None\n            if path.is_symlink():\n                raise HTTPException(status_code=404)','''        if name:
            try:
                parts = route_path(name.removesuffix("/")).parts
            except ValueError:
                raise HTTPException(status_code=404) from None
            for part in parts:
                path /= part
                if path.is_symlink():
                    raise HTTPException(status_code=404)''')
p.write_text(s)
PY
rg -n 'save_snapshot\(|item.name|folder, name|Snapshot\(' md4a_snapshot.py**
Status: Completed

Terminal:
```
116:    return Snapshot(Path(host, *parts), with_extension(name), content, with_extension(leaf))
143:    return Snapshot(
176:def save_snapshot(
278:        and not item.name.startswith("index.")
279:        and route.name != Path(item.name).stem
281:        route /= Path(item.name).stem
309:            name = item.name if route.parts else item.flat_name
325:            path = save_snapshot(
326:                folder, name, item.content, args.overwrite_duplicates

```


## Assistant

<thinking>


**Writing two-process localhost tests**
</thinking>

**Tool Call: python3 - <<'PY'
from pathlib import Path
p=Path('../Readme.md')
s=p.read_text()
start=s.index('Run the standalone wrapper')
end=s.index('## Development Notes',start)
s=s[:start]+'''From the repository root, install the standalone CLI dependency and pull a page:

```sh
python -m pip install 'md4a-fastapi[server]==0.2.0'
python scripts/md4a_snapshot.py --root-save-dir snapshots https://example.com/
```

The CLI requests native Markdown first and falls back to HTML. An HTML pull
starts a server at `127.0.0.1:8000`. A Markdown-only pull saves and exits.
Use `--serve` to start the server for either format, or `--no-serve` to save
and exit for both. To reopen existing snapshots without fetching them again:

```sh
python scripts/md4a_snapshot.py --serve --root-serve-from-dir snapshots
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/example.com/
```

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
python scripts/md4a_snapshot.py --no-serve --new-route https://example.com/ reviews/home
```

Use `--host` and `--port` to change the listening address. URL pulls accept
repeatable `--allowed-host` and optional `--allow-private-addresses`.
Markdown requests convert saved HTML through md4a middleware. Browser HTML
responses use a sandbox policy that disables scripts and external assets.

'''+s[end:]
p.write_text(s)
PY
../.venv2/bin/black md4a_snapshot.py && ../.venv2/bin/ruff check md4a_snapshot.py ../tests/test_md4a_snapshot.py**
Status: Completed

Terminal:
```
reformatted md4a_snapshot.py

All done! ✨ 🍰 ✨
1 file reformatted.
All checks passed!

```


## Assistant

<thinking>


**Verifying live status**
</thinking>

**Tool Call: ../.venv2/bin/pytest -q ../tests/test_md4a_snapshot.py**
Status: Completed

Terminal:
```
........                                                                 [100%]
=============================== warnings summary ===============================
../.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1
  /home/allisone/Projects/ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 0.76s

```


**Tool Call: git diff --check && ../.venv2/bin/python md4a_snapshot.py --help**
Status: Completed

Terminal:
```
usage: md4a_snapshot.py [-h] [-o ROOT_SAVE_DIR]
                        [--root-serve-from-dir ROOT_SERVE_FROM_DIR]
                        [--layout {grouped,per-source,flat}]
                        [--route SOURCE DIR] [--new-route SOURCE DIR]
                        [--overwrite-duplicates | --no-overwrite-duplicates | --force-overwrite-duplicates | --no-force-overwrite-duplicates]
                        [--interactive] [--confirm | --no-confirm] [--quiet |
                        --verbose] [--serve | --no-serve] [--host HOST]
                        [--port PORT] [--allowed-host HOST]
                        [--allow-private-addresses] [--timeout TIMEOUT]
                        [--max-bytes MAX_BYTES]
                        [URL_OR_FILE ...]

Save URL or local snapshots. Serve the snapshot tree after an HTML pull.

positional arguments:
  URL_OR_FILE

options:
  -h, --help            show this help message and exit
  -o, --output-dir, --root-save-dir ROOT_SAVE_DIR
                        snapshot destination (default: md4a-snapshots)
  --root-serve-from-dir ROOT_SERVE_FROM_DIR
                        existing tree to serve (default: save directory)
  --layout {grouped,per-source,flat}
                        group by domain/path (default), allocate a fresh
                        folder per pull, or save at the root
  --route SOURCE DIR    save this source under a named relative route;
                        repeatable
  --new-route SOURCE DIR
                        allocate a fresh named route for this source;
                        repeatable
  --overwrite-duplicates, --no-overwrite-duplicates, --force-overwrite-duplicates, --no-force-overwrite-duplicates
                        replace the original filename (default: number
                        duplicates)
  --interactive, -i     prompt for each destination and confirm each save
  --confirm, --no-confirm
                        confirm each save (default: interactive mode only)
  --quiet, -q           suppress routine output
  --verbose, -v         print source and serving details
  --serve, --no-serve   force serving (also works without sources) or save
                        only
  --host HOST           server bind address
  --port PORT
  --allowed-host HOST
  --allow-private-addresses
  --timeout TIMEOUT
  --max-bytes MAX_BYTES

```


**Tool Call: ../.venv2/bin/python - <<'PY'
import functools, subprocess, sys, time, threading
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from tempfile import TemporaryDirectory
import httpx
import socket
with TemporaryDirectory() as folder:
    base = Path(folder)
    src = base / 'origin' / 'guide'
    src.mkdir(parents=True)
    def page(text): (src / 'index.html').write_text(f'<html><body><h1>{text}</h1></body></html>')
    page('First')
    origin = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(SimpleHTTPRequestHandler, directory=src.parent))
    threading.Thread(target=origin.serve_forever, daemon=True).start()
    host = f'127.0.0.1:{origin.server_port}'
    source = f'http://{host}/guide/'
    cmd = [sys.executable, 'md4a_snapshot.py', '-o', str(base/'saved'), '--allow-private-addresses']
    subprocess.run([*cmd,'--no-serve',source],check=True)
    page('Second')
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    child = subprocess.Popen([*cmd,'--port',str(port),source])
    try:
        url = f'http://127.0.0.1:{port}/{host}/guide/'
        with httpx.Client(timeout=2,trust_env=False) as client:
            for _ in range(100):
                if child.poll() is not None: raise RuntimeError('server exited')
                try: r = client.get(url); break
                except httpx.ConnectError: time.sleep(.05)
            else: raise RuntimeError('server did not start')
            assert r.status_code == 200 and 'First' in r.text
            assert client.get(url+'index-2.html',headers={'Accept':'text/markdown'}).text.strip() == '# Second'
            print('Verified two pulls, directory root and numbered Markdown response')
    finally:
        child.terminate()
        child.wait(5)
        origin.shutdown()
PY**
Status: Completed

Terminal:
```
127.0.0.1 - - [23/Nov/2026 04:42:16] "GET /guide/ HTTP/1.1" 200 -
127.0.0.1 - - [23/Nov/2026 04:42:16] "GET /guide/ HTTP/1.1" 200 -
Saved /tmp/tmpal4rrlgb/saved/127.0.0.1:43487/guide/index.html
127.0.0.1 - - [23/Nov/2026 04:42:17] "GET /guide/ HTTP/1.1" 200 -
127.0.0.1 - - [23/Nov/2026 04:42:17] "GET /guide/ HTTP/1.1" 200 -
Saved /tmp/tmpal4rrlgb/saved/127.0.0.1:43487/guide/index-2.html
Serving /tmp/tmpal4rrlgb/saved
  /127.0.0.1%3A43487/guide/  (file: /127.0.0.1%3A43487/guide/index-2.html)
INFO:     Started server process [2278349]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:60441 (Press CTRL+C to quit)
INFO:     127.0.0.1:42588 - "GET /127.0.0.1%3A43487/guide/ HTTP/1.1" 200 OK
INFO:     127.0.0.1:42588 - "GET /127.0.0.1%3A43487/guide/index-2.html HTTP/1.1" 200 OK
INFO:     Shutting down
INFO:     Waiting for application shutdown.
INFO:     Application shutdown complete.
INFO:     Finished server process [2278349]
Verified two pulls, directory root and numbered Markdown response

```


## Assistant

<thinking>


**Checking README formatting**
</thinking>

**Tool Call: command -v prettier
rg -n 'def make_folder|NamedTemporaryFile|def main|def create_app|def remote_snapshot|## Markdown snapshots' md4a_snapshot.py ../Readme.md
git status --short**
Status: Completed

Terminal:
```
../Readme.md:167:## Markdown snapshots
md4a_snapshot.py:101:def remote_snapshot(url: str, kind: str, content: str) -> Snapshot:
md4a_snapshot.py:162:def make_folder(root: Path, route: Path, fresh: bool) -> Path:
md4a_snapshot.py:187:    with tempfile.NamedTemporaryFile(
md4a_snapshot.py:225:def create_app(root: Path, max_bytes: int) -> FastAPI:
md4a_snapshot.py:342:def main() -> int:
 M ../.env.example
 M ../Readme.md
 M ../requirements.txt
 M seed-env-images.sh
 M seed_images.py
 M ../tests/test_main.py
?? ../md4a-snapshots/
?? count_tokens.py
?? md4a_snapshot.py
?? ../temp_html.out
?? ../temp_md4a.out
?? ../temp_pin_html.out
?? ../temp_pin_md4a.out
?? ../tests/test_md4a_snapshot.py

```


## Assistant

<thinking>


**Adjusting link overwrite logic**
</thinking>

**Tool Call: python3 - <<'PY'
from pathlib import Path
p=Path('md4a_snapshot.py')
s=p.read_text().replace('''    with tempfile.NamedTemporaryFile(
        dir=folder, prefix=".snapshot-", delete=False
    ) as tmp:
        staged = Path(tmp.name)
    try:
        staged.write_text(content, encoding="utf-8")''','''    tmp = tempfile.NamedTemporaryFile(dir=folder, prefix=".snapshot-", delete=False)
    staged = Path(tmp.name)
    try:
        with tmp:
            tmp.write(content.encode("utf-8"))''')
p.write_text(s)
PY
../.venv2/bin/black --check md4a_snapshot.py ../tests/test_md4a_snapshot.py && ../.venv2/bin/ruff check md4a_snapshot.py ../tests/test_md4a_snapshot.py && ../.venv2/bin/pytest -q ../tests/test_md4a_snapshot.py**
Status: Failed

Terminal:
```
All done! ✨ 🍰 ✨
2 files would be left unchanged.
SIM115 Use a context manager for opening files
   --> md4a_snapshot.py:187:11
    |
185 |     target = folder / component(name)
186 |     # Publish only complete files, including when multiple pulls race for a name.
187 |     tmp = tempfile.NamedTemporaryFile(dir=folder, prefix=".snapshot-", delete=False)
    |           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
188 |     staged = Path(tmp.name)
189 |     try:
    |

Found 1 error.

```


## Assistant

<thinking>


**Using temporary directory**
</thinking>

**Tool Call: python3 - <<'PY'
from pathlib import Path
p=Path('md4a_snapshot.py')
s=p.read_text().replace('''    tmp = tempfile.NamedTemporaryFile(dir=folder, prefix=".snapshot-", delete=False)
    staged = Path(tmp.name)
    try:
        with tmp:
            tmp.write(content.encode("utf-8"))''','''    with tempfile.TemporaryDirectory(dir=folder, prefix=".snapshot-") as staging:
        staged = Path(staging) / "content"
        staged.write_text(content, encoding="utf-8")''').replace('    finally:\n        staged.unlink(missing_ok=True)\n','')
p.write_text(s)
PY
../.venv2/bin/black --check md4a_snapshot.py ../tests/test_md4a_snapshot.py && ../.venv2/bin/ruff check md4a_snapshot.py ../tests/test_md4a_snapshot.py && ../.venv2/bin/pytest -q ../tests/test_md4a_snapshot.py**
Status: Completed

Terminal:
```
All done! ✨ 🍰 ✨
2 files would be left unchanged.
All checks passed!
........                                                                 [100%]
=============================== warnings summary ===============================
../.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1
  /home/allisone/Projects/ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 0.46s

```


## Assistant

`md4a_snapshot.py` now saves snapshots by domain and path. Pulling `https://example.com/docs/` twice saves `example.com/docs/index.html` and `example.com/docs/index-2.html`. After a restart, **`/example.com/docs/` still serves the original index**, and both files remain available by filename. Pulling `https://example.com/docs/tips.html` adds `tips.html` to that same directory.

Markdown-only batches still save and exit, as requested. To reopen the saved tree without fetching anything again, run this from `scripts/`:

```sh
../.venv2/bin/python md4a_snapshot.py --serve --root-serve-from-dir ./snapshots
```

| To do this | Use |
|---|---|
| Choose where pulls are saved | `--root-save-dir DIR` or `-o DIR` |
| Give one source a named route | `--route SOURCE DIR` |
| Allocate a fresh named route, numbering folder collisions | `--new-route SOURCE DIR` |
| Give every pull a fresh folder | `--layout per-source` |
| Keep the original `/<filename>` layout | `--layout flat` |
| Replace the original file instead of numbering duplicates | `--overwrite-duplicates` |
| Choose folders interactively or control save prompts | `--interactive`, `--confirm`, `--no-confirm` |
| Adjust terminal output | `--quiet` or `--verbose` |

I treated extensionless URLs such as `/guide` as directory routes, like `/guide/`. When a directory has no `index.*`, its route serves the first eligible filename alphabetically.

**Verified:** Eight regression tests passed, along with Ruff and Black. A live two-pull check confirmed that the directory URL served the first version and the numbered URL returned the second version as Markdown. [CLI usage and examples](/home/allisone/Projects/ArtazzenDotCom/Readme.md:167) · [Regression tests](/home/allisone/Projects/ArtazzenDotCom/tests/test_md4a_snapshot.py)

## User

before we get too many files spread out throughout this repo.. lets copy all these files into a new folder in the ~/Projects/md4a-fastapi folder

## Assistant

I’ll identify the snapshot CLI, tests, and docs, then copy them into a self-contained folder under `~/Projects/md4a-fastapi` and verify the copy there.

**Tool Call: Search for 'md4a-fastapi' in MEMORY.md**
Status: Completed

178:# Task Group: md4a-fastapi repository social card
180:applies_to: cwd=/home/allisone/Projects/md4a-fastapi; reuse_rule=check current README and publication status before reusing copy.
186:- rollout_summaries/2026-10-21T15-30-32-XYKS-md4a_fastapi_social_card_generation.md (cwd=/home/allisone/Projects/md4a-fastapi, rollout_path=/home/allisone/.codex/sessions/2026/10/21/rollout-2026-10-21T08-30-33-01a15f15-e5a6-73d1-863b-a21f16ded902.jsonl, updated_at=2026-10-28T01:28:54+00:00, thread_id=01a15f15-e5a6-73d1-863b-a21f16ded902)
190:- assets/social/md4a-fastapi-social-card.png, md4a-fastapi-social-card.prompt.txt, repository-open-graph-template.png, imagegen, Accept: text/markdown, EARLY ALPHA
199:- `assets/social/md4a-fastapi-social-card.png` and its `.prompt.txt` contain the generated card and reproducible prompt. At the time, README described early alpha Markdown content negotiation for FastAPI/ASGI and Flask/WSGI, and no PyPI publication. Recheck current state. [Task 1]


**Tool Call: rg -n '^(## |from |import )' ../Readme.md ../tests/test_md4a_snapshot.py count_tokens.py | tail -85 && ls -lh ../temp*.out ../md4a-snapshots/***
Status: Completed

Terminal:
```
count_tokens.py:7:from __future__ import annotations
count_tokens.py:9:import argparse
count_tokens.py:10:import json
count_tokens.py:11:import sys
count_tokens.py:12:from pathlib import Path
../tests/test_md4a_snapshot.py:1:import sys
../tests/test_md4a_snapshot.py:2:from pathlib import Path
../tests/test_md4a_snapshot.py:4:import pytest
../tests/test_md4a_snapshot.py:5:from fastapi.testclient import TestClient
../tests/test_md4a_snapshot.py:10:from scripts import md4a_snapshot as cli
../Readme.md:7:## Highlights
../Readme.md:18:## Requirements
../Readme.md:24:## Quick Start
../Readme.md:38:## Project Layout
../Readme.md:70:## Route Map
../Readme.md:93:## Metadata Workflow
../Readme.md:106:## AI Metadata Support
../Readme.md:117:## Environment Variables
../Readme.md:140:## Testing
../Readme.md:149:## Useful Commands
../Readme.md:167:## Markdown snapshots
../Readme.md:235:## Development Notes
../Readme.md:244:## Contributing
../Readme.md:251:## License & Credits
-rw-r--r-- 1 allisone allisone 1.4M Nov 23 02:55 ../md4a-snapshots/index-2.html
-rw-r--r-- 1 allisone allisone 1.4M Nov 23 02:48 ../md4a-snapshots/index.html
-rw-r--r-- 1 allisone allisone  30K Nov 23 01:12 ../temp_html.out
-rw-r--r-- 1 allisone allisone 6.0K Nov 23 01:13 ../temp_md4a.out
-rw-r--r-- 1 allisone allisone 1.3M Nov 23 02:00 ../temp_pin_html.out
-rw-r--r-- 1 allisone allisone 3.2K Nov 23 03:15 ../temp_pin_md4a.out

```


**Tool Call: pwd && git status --short --branch && rg --files --hidden -g '!**/.git/**' -g '!**/.venv*/**' -g '!**/.claude/**' -g '!**/__pycache__/**' .. | rg -i 'md4a|snapshot|count_tokens|temp_(html|pin)' | head -100**
Status: Completed

Terminal:
```
/home/allisone/Projects/ArtazzenDotCom/scripts
## feat/seed-pr-env-from-bucket...origin/feat/seed-pr-env-from-bucket
 M ../.env.example
 M ../Readme.md
 M ../requirements.txt
 M seed-env-images.sh
 M seed_images.py
 M ../tests/test_main.py
?? ../md4a-snapshots/
?? count_tokens.py
?? md4a_snapshot.py
?? ../temp_html.out
?? ../temp_md4a.out
?? ../temp_pin_html.out
?? ../temp_pin_md4a.out
?? ../tests/test_md4a_snapshot.py
../temp_md4a.out
../temp_pin_md4a.out
../temp_html.out
../md4a-snapshots/index-2.html
../md4a-snapshots/index.html
../temp_pin_html.out
../scripts/md4a_snapshot.py
../scripts/count_tokens.py
../tests/test_md4a_snapshot.py

```


**Tool Call: git -C ~/Projects/md4a-fastapi status --short --branch && ls -a ~/Projects/md4a-fastapi && rg --files ~/Projects/md4a-fastapi | rg 'AGENTS.md|snapshot|examples/|pytest.ini' | head -90**
Status: Completed

Terminal:
```
## main...origin/main
?? assets/
.
..
.git
.github
.gitignore
.gstack
.md4a-cache
.pytest_cache
.ruff_cache
.venv
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
QUICKSTART.md
README.md
SECURITY.md
assets
md4a
pyproject.toml
tests
the-agentic-internet.md
uv.lock
/home/allisone/Projects/md4a-fastapi/AGENTS.md

```


**Tool Call: cat ~/Projects/md4a-fastapi/AGENTS.md && cat ~/Projects/md4a-fastapi/pyproject.toml | head -110**
Status: Completed

Terminal:
```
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
- Build backend: Hatchling
- License: MIT

## Repository map

- `md4a/middleware.py` — intercepts eligible GET requests, negotiates Markdown,
  invokes providers, converts successful HTML responses, and caches results.
- `md4a/wsgi.py` — `MarkdownForAgentsWSGIMiddleware`, the same behavior for WSGI
  applications. It must not import FastAPI, Starlette, or httpx.
- `md4a/_negotiation.py` — framework-neutral `Accept` parsing, charset lookup, `Vary`
  merging, and the HTML representation headers; shared by both middlewares.
- `md4a/client.py` — requests remote URLs with `Accept: text/markdown`; validates
  schemes, redirects, host allowlists, status codes, media type, and response size.
- `md4a/store.py` — `MemoryStore`, filesystem-backed `FileStore`, and the store protocol.
  Both stores support `ttl`, `delete`, and `clear`; the protocol itself is `get`/`put`.
- `md4a/app.py` — standalone FastAPI application with `/health` and `/fetch`.
- `md4a/cli.py` — `md4a fetch` and `md4a serve` commands.
- `md4a/__init__.py` — public exports, loaded on first use so that `md4a.wsgi` does not
  pull in the ASGI stack, and the canonical runtime `__version__`.
- `tests/` — unit and integration-style tests using pytest and FastAPI TestClient.
- `.github/workflows/` — CI, CodeQL, and PyPI publishing automation.
- `README.md`, `QUICKSTART.md` — user installation and usage documentation.
- `CONTRIBUTING.md`, `SECURITY.md` — contributor and vulnerability guidance.

## Request and content flow

For middleware requests:

1. Non-HTTP, non-GET, or requests that do not accept `text/markdown` pass through.
2. Cached or provider-supplied Markdown is returned first.
3. Otherwise, the wrapped application runs normally.
4. Successful HTML may be converted to Markdown and cached.
5. Existing Markdown is cached; JSON and other response types pass through unchanged.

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
- Content stores do not persist response headers. Register security/CORS/auth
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

`main` is protected. Work on `feat/`, `fix/`, `docs/`, or `chore/` branches and open
a pull request; do not push directly to `main`. Use focused conventional-style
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

1. Confirm the PyPI Trusted Publisher matches owner `adamtasteslikegood`, repository
   `md4a-fastapi`, workflow `publish.yml`, and environment `pypi`.
2. Update both version declarations and release notes.
3. Run the complete local suite and confirm required PR checks and security scans.
4. Merge through protected `main`, then publish the GitHub Release.
5. Verify the actual PyPI project, artifacts, metadata, and installation afterward.

## Documentation maintenance

Keep this file and all user documentation aligned with real behavior and commands.
Update `AGENTS.md` after material architecture, dependency, workflow, security,
branch-policy, or release-process changes.
[build-system]
requires = ["hatchling>=1.27"]
build-backend = "hatchling.build"

[project]
name = "md4a-fastapi"
version = "0.1.0"
description = "Markdown for Agents discovery, storage, and middleware for FastAPI"
readme = "README.md"
requires-python = ">=3.11"
license = "MIT"
license-files = ["LICENSE"]
keywords = ["agents", "ai", "asgi", "fastapi", "markdown"]
classifiers = [
  "Development Status :: 3 - Alpha",
  "Framework :: FastAPI",
  "License :: OSI Approved :: MIT License",
  "Operating System :: OS Independent",
  "Programming Language :: Python :: 3",
  "Programming Language :: Python :: 3.11",
  "Programming Language :: Python :: 3.12",
  "Programming Language :: Python :: 3.13",
  "Programming Language :: Python :: 3.14",
  "Typing :: Typed",
]
dependencies = [
  "anyio>=3.6.2,<5",
  "beautifulsoup4>=4.12,<5",
  "fastapi>=0.115,<1",
  "httpx>=0.27,<1",
  "markdownify>=0.13,<2",
  "uvicorn[standard]>=0.30,<1",
]

[project.optional-dependencies]
test = [
  "pytest>=8,<10",
  "ruff>=0.12,<1",
  "trio>=0.25,<1",
]

[project.scripts]
md4a = "md4a.cli:main"

[project.urls]
Documentation = "https://github.com/adamtasteslikegood/md4a-fastapi#readme"
Issues = "https://github.com/adamtasteslikegood/md4a-fastapi/issues"
Repository = "https://github.com/adamtasteslikegood/md4a-fastapi"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.hatch.build.targets.wheel]
packages = ["md4a"]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "UP"]

```


**Tool Call: cat count_tokens.py | head -90 && sed -n '167,236p' ../Readme.md && git diff -- ../requirements.txt | head -65 && rg -n 'md4a|snapshot|token' ../.env.example ../tests/test_main.py | tail -25**
Status: Completed

Terminal:
```
#!/usr/bin/env python3
"""Count a text file's contribution to an LLM context.

Install the CLI dependency with `python -m pip install tiktoken`.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count input tokens in one or more complete UTF-8 text files.",
        epilog=(
            "Counts exclude message wrappers and any separators you add. "
            "The total sums independently tokenized files."
        ),
        allow_abbrev=False,
    )
    parser.add_argument("files", nargs="+", type=Path, metavar="FILE")
    tokenizer = parser.add_mutually_exclusive_group()
    tokenizer.add_argument(
        "--model", help="use the tokenizer mapped to an OpenAI model"
    )
    tokenizer.add_argument(
        "--encoding", help="use a named tiktoken encoding (default: o200k_base)"
    )
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="emit one JSON object")
    output.add_argument(
        "--jsonl", action="store_true", help="stream one record per file and a total"
    )
    args = parser.parse_intermixed_args()

    try:
        import tiktoken
    except ModuleNotFoundError as exc:
        if exc.name != "tiktoken":
            raise
        parser.error("install the tokenizer with: python -m pip install tiktoken")

    try:
        if args.model is not None:
            encoding = tiktoken.encoding_for_model(args.model)
        else:
            encoding = tiktoken.get_encoding(args.encoding or "o200k_base")
    except KeyError:
        parser.error(f"no tokenizer mapping for {args.model!r}; specify --encoding")
    except ValueError as exc:
        parser.error(str(exc))

    files = []
    total = 0
    if not (args.json or args.jsonl):
        print(f"Encoding: {encoding.name}")

    for path in args.files:
        try:
            content = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            print(f"{parser.prog}: {path}: {exc}", file=sys.stderr)
            return 1
        count = len(encoding.encode_ordinary(content))
        total += count
        record = {"file": str(path), "input_tokens": count}
        if args.jsonl:
            print(
                json.dumps({"type": "file", "encoding": encoding.name, **record}),
                flush=True,
            )
        elif args.json:
            files.append(record)
        else:
            print(f"{path}: {count:,} input tokens")

    summary = {"encoding": encoding.name, "total_input_tokens": total}
    if args.jsonl:
        print(json.dumps({"type": "total", **summary}), flush=True)
    elif args.json:
        print(json.dumps({**summary, "files": files}, indent=2))
    elif len(args.files) > 1:
        print(f"Total: {total:,} input tokens")
    return 0


if __name__ == "__main__":
## Markdown snapshots

From the repository root, install the standalone CLI dependency and pull a page:

```sh
python -m pip install 'md4a-fastapi[server]==0.2.0'
python scripts/md4a_snapshot.py --root-save-dir snapshots https://example.com/
```

The CLI requests native Markdown first and falls back to HTML. An HTML pull
starts a server at `127.0.0.1:8000`. A Markdown-only pull saves and exits.
Use `--serve` to start the server for either format, or `--no-serve` to save
and exit for both. To reopen existing snapshots without fetching them again:

```sh
python scripts/md4a_snapshot.py --serve --root-serve-from-dir snapshots
curl -H 'Accept: text/markdown' http://127.0.0.1:8000/example.com/
```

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
python scripts/md4a_snapshot.py --no-serve --new-route https://example.com/ reviews/home
```

Use `--host` and `--port` to change the listening address. URL pulls accept
repeatable `--allowed-host` and optional `--allow-private-addresses`.
Markdown requests convert saved HTML through md4a middleware. Browser HTML
responses use a sandbox policy that disables scripts and external assets.

## Development Notes

diff --git a/requirements.txt b/requirements.txt
index 2d16f3f..291b77a 100644
--- a/requirements.txt
+++ b/requirements.txt
@@ -4,8 +4,6 @@ ast-serialize==0.12.1
 attrs==26.1.0
 bandit==1.9.4
 black==26.10.1
-boto3==1.44.1
-botocore==1.44.9
 certifi==2026.10.23
 click==8.5.0
 coverage==7.17.3
@@ -23,7 +21,6 @@ idna==3.20
 iniconfig==2.3.1
 itsdangerous==2.2.0
 jinja2==3.1.6
-jmespath==1.1.0
 jsonschema==4.26.0
 jsonschema-specifications==2025.9.1
 librt==0.16.0
@@ -47,7 +44,6 @@ pygments==2.21.0
 pytest==9.1.1
 pytest-asyncio==1.5.0
 pytest-cov==7.1.0
-python-dateutil==2.9.0.post0
 python-dotenv==1.2.4
 python-multipart==0.0.32
 pytokens==0.4.1
@@ -58,10 +54,8 @@ rich-toolkit==0.20.6
 rignore==0.8.1
 rpds-py==2026.9.1
 ruff==0.17.4
-s3transfer==0.19.3
 sentry-sdk==2.74.0
 shellingham==1.5.4
-six==1.17.0
 sniffio==1.3.1
 starlette==1.10.0
 stevedore==5.10.0
../tests/test_main.py:852:        content='{"ai": {"max_output_tokens": 1e999}}',
../tests/test_main.py:857:    assert response.json()["ai"]["max_output_tokens"] == 9400
../tests/test_main.py:903:def test_admin_config_clamps_output_tokens(monkeypatch, tmp_path):
../tests/test_main.py:912:            "/admin/config", json={"ai": {"max_output_tokens": value}}, auth=auth
../tests/test_main.py:914:        return response.json()["ai"]["max_output_tokens"]
../tests/test_main.py:922:    assert json.loads((tmp_path / "ai.json").read_text())["max_output_tokens"] == 9400
../tests/test_main.py:975:    assert f'data-input-tokens="{catalog["estimated_input_tokens_per_image"]}"' in page
../tests/test_main.py:980:    assert 'id="ai-tokens" min="4000" max="14000"' in page
../tests/test_main.py:986:def test_gpt6_models_get_token_floor_and_no_temperature(monkeypatch, tmp_path):
../tests/test_main.py:987:    """GPT-6 models are reasoning models: token minimum, no temperature sent."""
../tests/test_main.py:991:        {"model": "gpt-6.1-sol", "max_output_tokens": 624},
../tests/test_main.py:993:    assert gallery_app._get_ai_config()["max_output_tokens"] == 4000
../tests/test_main.py:1935:    persist — the pre-call snapshot must not be written back wholesale."""
../tests/test_main.py:1942:        # flight: the on-disk sidecar changes under the caller's snapshot —
../tests/test_main.py:1965:    # ai_fields are not resurrected from the pre-call snapshot.
../tests/test_main.py:3771:    monkeypatch.setattr(gallery_app.config, "CLOUDFLARE_API_TOKEN", "token")
../tests/test_main.py:3809:def test_public_image_stale_token_redirects_to_current(client, tmp_path, monkeypatch):
../tests/test_main.py:3827:    token = media.version_token(image_root / "a.jpg")
../tests/test_main.py:3830:        f"/images/{token}/a.jpg",
../tests/test_main.py:3832:        f"/images/{media.version_token(thumb)}/.derived/{thumb.name}",
../tests/test_main.py:4054:    old_token = media.version_token(source)
../tests/test_main.py:4061:    assert media.version_token(source) != old_token
../tests/test_main.py:4175:    assert kwargs["headers"] == {"Authorization": "Bearer token"}
../.env.example:17:# Startup fallback for the admin "Max output tokens" setting. Kept inside
../.env.example:28:# image purges its edge copies. The token needs only Zone -> Cache Purge.

```


## Assistant

<thinking>


**Copying related assets**
</thinking>

**Tool Call: git switch -c chore/snapshot-cli-folder**
Status: Completed

Terminal:
```
Switched to a new branch 'chore/snapshot-cli-folder'

```


**Tool Call: python3 - <<'PY'
from pathlib import Path
from shutil import copy2, copytree
from filecmp import cmp
src = Path.cwd().parent
dest = Path.home() / 'Projects/md4a-fastapi/snapshot-cli'
dest.mkdir()
for name in ('scripts', 'tests', 'captures'):
    (dest / name).mkdir()
paths = {Path(p): Path(p) for p in ('scripts/md4a_snapshot.py','scripts/count_tokens.py','tests/test_md4a_snapshot.py')}
for name in ('temp_html.out','temp_md4a.out','temp_pin_html.out','temp_pin_md4a.out'):
    paths[Path(name)] = Path('captures') / name
for source, target in paths.items():
    copy2(src/source, dest/target)
    assert cmp(src/source, dest/target, shallow=False)
copytree(src/'md4a-snapshots', dest/'md4a-snapshots')
for origin in (src/'md4a-snapshots').rglob('*'):
    if origin.is_file():
        assert cmp(origin, dest/origin.relative_to(src), shallow=False)
readme = (src/'Readme.md').read_text()
section = readme.split('## Markdown snapshots\n',1)[1].split('\n## Development Notes',1)[0]
section = section.replace('From the repository root','From the `snapshot-cli/` directory')
(dest/'README.md').write_text('# Markdown snapshots\n'+section+'\nRun the regression tests from this directory with `python -m pytest -q tests/`.\n')
(dest/'.gitignore').write_text('/captures/\n/md4a-snapshots/\n/snapshots/\n')
PY**
Status: Completed

Terminal:
```

```


**Tool Call: /home/allisone/Projects/ArtazzenDotCom/.venv2/bin/python -m pytest -q tests/**
Status: Completed

Terminal:
```
........                                                                 [100%]
=============================== warnings summary ===============================
../../ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1
  /home/allisone/Projects/ArtazzenDotCom/.venv2/lib/python3.13/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 0.66s

```


**Tool Call: /home/allisone/Projects/ArtazzenDotCom/.venv2/bin/python scripts/md4a_snapshot.py --help | head -5 && git status --short -uall -- . && git check-ignore captures/*.out md4a-snapshots/*.html**
Status: Completed

Terminal:
```
usage: md4a_snapshot.py [-h] [-o ROOT_SAVE_DIR]
                        [--root-serve-from-dir ROOT_SERVE_FROM_DIR]
                        [--layout {grouped,per-source,flat}]
                        [--route SOURCE DIR] [--new-route SOURCE DIR]
                        [--overwrite-duplicates | --no-overwrite-duplicates | --force-overwrite-duplicates | --no-force-overwrite-duplicates]
?? .gitignore
?? README.md
?? scripts/count_tokens.py
?? scripts/md4a_snapshot.py
?? tests/test_md4a_snapshot.py
captures/temp_html.out
captures/temp_md4a.out
captures/temp_pin_html.out
captures/temp_pin_md4a.out
md4a-snapshots/index-2.html
md4a-snapshots/index.html

```


## Assistant

Copied the snapshot CLI, token counter, regression tests, and usage docs into [~/Projects/md4a-fastapi/snapshot-cli](/home/allisone/Projects/md4a-fastapi/snapshot-cli). The two saved HTML snapshots and four capture files are there too, with Git ignore rules for those outputs. The originals remain in Artazzen.

All **8 tests passed** from the new folder using `md4a-fastapi` 0.2.0. The copy is on the local branch `chore/snapshot-cli-folder`, with no commit or push. [Usage guide](/home/allisone/Projects/md4a-fastapi/snapshot-cli/README.md)
