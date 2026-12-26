"""Check a main PR using Git blobs only, without importing the candidate package."""

import ast
import json
import os
import re
import subprocess
import tomllib
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

from markdown_it import MarkdownIt

VERSION = r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
PACKAGE = "md4a/__init__.py"


def read_blob(sha: str, path: str) -> str:
    return subprocess.check_output(["git", "cat-file", "blob", f"{sha}:{path}"]).decode()


def package_version(sha: str, source: str) -> str:
    text = read_blob(sha, PACKAGE)
    assignments = [
        node.lineno
        for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.Name)
        and node.id == "__version__"
        and isinstance(node.ctx, ast.Store)
    ]
    lines = text.split("\n")
    versions = [i for i, line in enumerate(lines, 1) if re.fullmatch(r'__version__ = ".*"', line)]
    if len(versions) != 1 or assignments != versions:
        raise ValueError(f'Expected one __version__ = "X.Y.Z" in {source} {PACKAGE}')
    match = re.fullmatch(rf'__version__ = "({VERSION})"', lines[versions[0] - 1])
    if not match:
        raise ValueError(f"Invalid __version__ in {source} {PACKAGE}")
    return match[1]


def check_metadata(sha: str, version: str) -> None:
    root = tomllib.loads(read_blob(sha, "pyproject.toml"))
    if (
        root["tool"]["hatch"]["version"] != {"path": PACKAGE}
        or "version" not in root["project"]["dynamic"]
        or "version" in root["project"]
    ):
        raise ValueError(f"Hatch must read the dynamic version from {PACKAGE}")

    alias = tomllib.loads(read_blob(sha, "meta/md4a/pyproject.toml"))["project"]
    if alias["version"] != version:
        raise ValueError(f"Expected md4a alias version {version}")
    extras = set(root["project"]["optional-dependencies"]) - {"test"}
    pins = {extra: [f"md4a-fastapi[{extra}]=={version}"] for extra in extras}
    if (
        alias["dependencies"] != [f"md4a-fastapi=={version}"]
        or alias["optional-dependencies"] != pins
    ):
        raise ValueError(f"The md4a alias and all public extras must pin md4a-fastapi=={version}")


def check_changelog(sha: str, version: str, today: date) -> None:
    text = read_blob(sha, "CHANGELOG.md")
    lines = text.split("\n")
    prefix = f"## [{version}] - "
    expected = {prefix + (today + timedelta(days=n)).isoformat() for n in (-1, 0, 1)}
    for token in MarkdownIt().parse(text):
        if token.type == "heading_open" and token.tag == "h2" and token.map:
            if lines[token.map[0]].rstrip() in expected:
                return
    raise ValueError(f"CHANGELOG.md needs '{prefix}YYYY-MM-DD' within one day of {today} UTC")


def check_release(pr: dict, today: date) -> None:
    base, head = pr["base"], pr["head"]
    if not head["repo"] or head["repo"]["id"] != base["repo"]["id"]:
        raise ValueError("Release PRs must come from the same repository")
    match = re.fullmatch(rf"release/v({VERSION})", head["ref"])
    if not match:
        raise ValueError("Expected a release/vX.Y.Z branch with no leading zeroes")
    version = match[1]
    if package_version(head["sha"], "head") != version:
        raise ValueError(f"Expected __version__ to match branch version {version}")
    previous = package_version(base["sha"], "base")
    if tuple(map(int, version.split("."))) <= tuple(map(int, previous.split("."))):
        raise ValueError(f"Version {version} must exceed base version {previous}")

    tags = subprocess.check_output(
        [
            "git",
            "for-each-ref",
            "--format=%(refname)",
            f"refs/tags/v{version}",
            f"refs/tags/{version}",
        ]
    )
    if tags:
        raise ValueError(f"Release tag v{version} is taken or conflicts with an existing tag")
    check_metadata(head["sha"], version)
    check_changelog(head["sha"], version, today)


if __name__ == "__main__":
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
    try:
        check_release(event["pull_request"], datetime.now(UTC).date())
    except (ValueError, KeyError, TypeError, SyntaxError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Release policy failed: {exc}") from exc
