"""The token counter, with a stand-in for tiktoken, which downloads its vocabularies."""

import json
import sys
from types import SimpleNamespace

import pytest
from scripts import count_tokens as cli


class Words:
    def __init__(self, name):
        self.name = name

    def encode_ordinary(self, text):
        return text.split()


@pytest.fixture(autouse=True)
def tokenizer(monkeypatch):
    def get_encoding(name):
        if name == "missing":
            raise ValueError("Unknown encoding missing")
        return Words(name)

    models = {"known": Words("model-encoding")}
    fake = SimpleNamespace(get_encoding=get_encoding, encoding_for_model=models.__getitem__)
    monkeypatch.setitem(sys.modules, "tiktoken", fake)


@pytest.fixture
def files(tmp_path):
    first, second = tmp_path / "a.md", tmp_path / "b.md"
    first.write_text("one two three", encoding="utf-8")
    second.write_text("four café", encoding="utf-8")
    return [first, second]


def run(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["count_tokens.py", *map(str, args)])
    return cli.main()


def test_text_output_totals_several_files(files, monkeypatch, capsys):
    assert run(monkeypatch, *files) == 0
    assert capsys.readouterr().out.splitlines() == [
        "Encoding: o200k_base",
        f"{files[0]}: 3 input tokens",
        f"{files[1]}: 2 input tokens",
        "Total: 5 input tokens",
    ]
    assert run(monkeypatch, files[0]) == 0
    assert "Total" not in capsys.readouterr().out


def test_json_and_jsonl_output(files, monkeypatch, capsys):
    assert run(monkeypatch, "--json", "--model", "known", *files) == 0
    result = json.loads(capsys.readouterr().out)
    assert result["encoding"] == "model-encoding"
    assert result["total_input_tokens"] == 5
    assert [entry["input_tokens"] for entry in result["files"]] == [3, 2]

    assert run(monkeypatch, "--jsonl", *files) == 0
    records = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [record["type"] for record in records] == ["file", "file", "total"]
    assert records[-1]["total_input_tokens"] == 5


def test_unreadable_input_exits_1(files, tmp_path, monkeypatch, capsys):
    binary = tmp_path / "binary.md"
    binary.write_bytes(b"\xff\xfe")
    for bad in (tmp_path / "missing.md", binary):
        assert run(monkeypatch, bad) == 1
        assert str(bad) in capsys.readouterr().err


@pytest.mark.parametrize(
    ("option", "message"),
    [
        (("--model", "unknown"), "no tokenizer mapping"),
        (("--encoding", "missing"), "Unknown encoding"),
    ],
)
def test_unknown_tokenizers_are_usage_errors(option, message, files, monkeypatch, capsys):
    with pytest.raises(SystemExit) as error:
        run(monkeypatch, *option, files[0])
    assert error.value.code == 2
    assert message in capsys.readouterr().err


def test_missing_tiktoken_says_how_to_install_it(files, monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "tiktoken", None)
    with pytest.raises(SystemExit) as error:
        run(monkeypatch, files[0])
    assert error.value.code == 2
    assert "pip install tiktoken" in capsys.readouterr().err
