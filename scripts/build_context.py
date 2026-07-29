from __future__ import annotations

import argparse
from pathlib import Path

from ai_workstation.context_builder import build_context, context_is_current, write_context


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build context/AI_CONTEXT.md from modular context files."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail when the generated context is missing or stale.",
    )
    parser.add_argument(
        "--context-dir",
        type=Path,
        default=Path("context"),
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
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


if __name__ == "__main__":
    raise SystemExit(main())
