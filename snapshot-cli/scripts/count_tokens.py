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
    raise SystemExit(main())
