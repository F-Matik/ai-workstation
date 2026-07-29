from __future__ import annotations

import argparse
from pathlib import Path

from ai_workstation.context_builder import build_context, context_is_current, write_context


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aiws")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser(
        "build-context",
        help="Generate context/AI_CONTEXT.md from modular context files.",
    )
    build_parser.add_argument(
        "--context-dir",
        type=Path,
        default=Path("context"),
    )
    build_parser.add_argument(
        "--check",
        action="store_true",
        help="Exit with an error when the generated file is stale.",
    )
    return parser


def main() -> int:
    args = create_parser().parse_args()

    if args.command == "build-context":
        result = build_context(args.context_dir)

        if args.check:
            if context_is_current(result):
                print(f"Context is current: {result.output_path}")
                return 0
            print(f"Context is stale or missing: {result.output_path}")
            return 1

        write_context(result)
        print(f"Generated {result.output_path} from {len(result.source_files)} context modules.")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
