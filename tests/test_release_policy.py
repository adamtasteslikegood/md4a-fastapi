"""Exercise the release check against immutable Git snapshots, not the working tree."""

import runpy
import subprocess
from datetime import date
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / ".github/scripts/release_policy.py"
pytestmark = pytest.mark.skipif(not SCRIPT.parents[1].exists(), reason=".github not in sdist")
TODAY = date(2028, 3, 1)
VERSION = "0.10.0"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def test_workflow_pins_the_reviewed_checker():
    workflow = SCRIPT.parents[1] / "workflows/release-policy.yml"
    blob = git("hash-object", str(SCRIPT))
    assert f"CHECKER_BLOB: {blob}" in workflow.read_text()


def snapshot():
    git("add", ".")
    return git("write-tree")


@pytest.fixture
def candidate(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    git("init", "-q")
    Path("md4a").mkdir()
    package = Path("md4a/__init__.py")
    package.write_text('__version__ = "0.9.9"\n')
    base = snapshot()
    git("tag", "v0.9.9", base)

    package.write_text(f'__version__ = "{VERSION}"\nraise RuntimeError("do not import")\n')
    Path("pyproject.toml").write_text(
        '[project]\ndynamic = ["version"]\n[project.optional-dependencies]\n'
        'server = []\nwsgi = []\ntest = []\n[tool.hatch.version]\npath = "md4a/__init__.py"\n'
    )
    Path("meta/md4a").mkdir(parents=True)
    Path("meta/md4a/pyproject.toml").write_text(
        f'[project]\nversion = "{VERSION}"\ndependencies = ["md4a-fastapi=={VERSION}"]\n'
        f'[project.optional-dependencies]\nserver = ["md4a-fastapi[server]=={VERSION}"]\n'
        f'wsgi = ["md4a-fastapi[wsgi]=={VERSION}"]\n'
    )
    Path("CHANGELOG.md").write_text(f"## [Unreleased]\n\n## [{VERSION}] - {TODAY}\n")
    return {
        "base": {"repo": {"id": 1}, "sha": base},
        "head": {"repo": {"id": 1}, "ref": f"release/v{VERSION}", "sha": snapshot()},
    }


def check(pr):
    runpy.run_path(str(SCRIPT))["check_release"](pr, TODAY)


@pytest.mark.parametrize("day", ["2028-02-29", "2028-03-01", "2028-03-02"])
def test_valid_release_uses_event_snapshots(candidate, day):
    Path("CHANGELOG.md").write_text(f"## [{VERSION}] - {day}\n")
    candidate["head"]["sha"] = snapshot()
    Path("CHANGELOG.md").unlink()
    Path("md4a/__init__.py").unlink()
    check(candidate)


@pytest.mark.parametrize("repo", [None, {"id": 2}])
def test_requires_same_repository(candidate, repo):
    candidate["head"]["repo"] = repo
    with pytest.raises(ValueError, match="same repository"):
        check(candidate)


@pytest.mark.parametrize(
    "branch",
    ["dev", "release/0.10.0", "release/v0.010.0", "release/v1.2.3-rc1", "release/v1.2.3;id"],
)
def test_requires_exact_branch(candidate, branch):
    candidate["head"]["ref"] = branch
    with pytest.raises(ValueError, match="release/vX.Y.Z"):
        check(candidate)


@pytest.mark.parametrize("base", [VERSION, "1.0.0", "invalid"])
def test_requires_increase_over_base(candidate, base):
    Path("md4a/__init__.py").write_text(f'__version__ = "{base}"\n')
    candidate["base"]["sha"] = snapshot()
    with pytest.raises(ValueError, match="base"):
        check(candidate)


@pytest.mark.parametrize("tag", [f"v{VERSION}", VERSION, f"v{VERSION}/child"])
def test_requires_unused_tag(candidate, tag):
    git("tag", tag, candidate["head"]["sha"])
    with pytest.raises(ValueError, match="tag"):
        check(candidate)


@pytest.mark.parametrize(
    ("file", "old", "new", "error"),
    [
        ("md4a/__init__.py", VERSION, "0.9.9", "__version__"),
        ("md4a/__init__.py", VERSION, '0.9.9"\n__version__ = "0.10.0', "__version__"),
        ("md4a/__init__.py", "raise", "__version__='0.9.9'\nraise", "__version__"),
        (
            "md4a/__init__.py",
            f'__version__ = "{VERSION}"',
            f'"""\n__version__ = "{VERSION}"\n"""',
            "__version__",
        ),
        ("pyproject.toml", "md4a/__init__.py", "elsewhere.py", "Hatch"),
        ("meta/md4a/pyproject.toml", VERSION, "0.9.9", "alias version"),
        ("meta/md4a/pyproject.toml", "fastapi==", "fastapi>=", "pin"),
        ("meta/md4a/pyproject.toml", "[wsgi]==", "[wsgi]~=", "pin"),
        ("meta/md4a/pyproject.toml", "wsgi =", "flask =", "pin"),
    ],
)
def test_rejects_mismatched_metadata(candidate, file, old, new, error):
    path = Path(file)
    path.write_text(path.read_text().replace(old, new, 1))
    candidate["head"]["sha"] = snapshot()
    with pytest.raises(ValueError, match=error):
        check(candidate)


@pytest.mark.parametrize(
    "changelog",
    [
        "## [Unreleased]",
        "## [0.9.9] - 2028-03-01",
        "## [0.10.0] - 2028-02-28",
        "## [0.10.0] - 2028-03-03",
        "## [0.10.0] - 2028-02-30",
        "## [0.10.0] - 20280301",
        "```\n## [0.10.0] - 2028-03-01\n```",
        "<!--\n## [0.10.0] - 2028-03-01\n-->",
    ],
)
def test_requires_dated_heading_in_utc_window(candidate, changelog):
    Path("CHANGELOG.md").write_text(changelog)
    candidate["head"]["sha"] = snapshot()
    with pytest.raises(ValueError, match="CHANGELOG"):
        check(candidate)
