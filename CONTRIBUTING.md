# Contributing

Thanks for helping improve `md4a-fastapi`. This project is in early alpha, so
focused issues and small pull requests are especially valuable.

## Before starting

1. Search existing issues and pull requests.
2. Open an issue for behavioral changes or larger designs.
3. Do not include secrets, credentials, private URLs, or sensitive fetched content.
4. Use a feature branch; direct pushes to `main` are not part of the workflow.

Security vulnerabilities should follow [SECURITY.md](SECURITY.md), not a public issue.

## Development setup

```bash
git clone https://github.com/adamtasteslikegood/md4a-fastapi.git
cd md4a-fastapi
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[test]'
```

## Make a change

Create a descriptive branch:

```bash
git switch -c feat/short-description
```

Keep changes scoped. Add or update tests for observable behavior, especially:

- `Accept` header parsing and content negotiation
- response media types and `Vary: Accept`
- redirects, allowlists, response limits, and error paths
- filesystem and in-memory storage behavior

## Local checks

Run the same baseline checks as CI:

```bash
ruff check .
ruff format --check .
pytest -q
python -m build
python -m twine check dist/*
```

Install the packaging tools for the final two commands when needed:

```bash
python -m pip install build twine
```

## Pull requests

- Complete the pull request template.
- Explain the user-visible outcome and any compatibility or security impact.
- Link the relevant issue when one exists.
- Keep CI and CodeQL green.
- Resolve review conversations before merge.
- Use a Conventional Commit-style title such as `feat:`, `fix:`, `docs:`, or `chore:`.

Target `dev` (the default branch) for ordinary changes. Reserve `main` for
release pull requests.

## Releases

Add user-visible changes under `## [Unreleased]` in [CHANGELOG.md](CHANGELOG.md)
as part of each pull request.

To release, a maintainer:

1. Cuts `release/vX.Y.Z` from reviewed `dev` in this repository and opens a
   pull request to `main`. Choose a numeric version higher than `main` with no
   leading zeroes and no existing `vX.Y.Z` or `X.Y.Z` tag. Set `__version__` in
   `md4a/__init__.py`, set the same version and exact dependency and extra pins
   in `meta/md4a/pyproject.toml`, and move the `Unreleased` entries under
   `## [X.Y.Z] - YYYY-MM-DD`. Use yesterday, today or tomorrow in UTC.
2. Reviews the release diff and merges once checks pass. Recheck the date
   and tag before merging: the check runs at PR event time, not continuously,
   and doesn't reserve a tag or check PyPI.
3. Publishes a GitHub release whose new tag `vX.Y.Z` targets the exact merged
   commit on `main` (not the default `dev`), using the changelog section as
   the release notes.
4. Approves the `pypi` environment deployment after checking the built
   `release-distributions` artifact.

The release publishes both `md4a-fastapi` and the `md4a` alias. The publish
workflow refuses a commit that is not on `main` and a tag that does not match
`__version__`. It uses PyPI Trusted Publishing through the protected
`pypi` GitHub environment.

Do not add API tokens to the repository or workflow files.

### Enabling the main-only release check

After the workflow lands on `dev`, let **Release policy (main)** succeed on
the first real release PR to `main`. It won't run on a PR to `dev`. Within
seven days of success, go to **Settings → Rules → Rulesets → protect main**
and require that exact check from **GitHub Actions**, keeping the branch
up-to-date requirement. Don't add it to the shared `main + default` ruleset.
Keep `pypi` approval in the publish workflow, not as a pre-merge deployment
requirement: publishing needs the commit to be on `main` first.

The read-only workflow also runs on PR edits so retargeting to `main` is
covered. Invalid candidates fail rather than skip (skipped jobs can satisfy
a required check). It reads files at the PR event's head and base SHAs, not
the synthetic merge commit. The workflow pins the checker by Git blob ID so
moving `dev` can't change the checker on a rerun. When editing the checker,
update `CHECKER_BLOB` with `git hash-object .github/scripts/release_policy.py`.
Review both changes together: the PR can change its own workflow, and selecting
GitHub Actions as the source doesn't pin the workflow or verify the release cut.
