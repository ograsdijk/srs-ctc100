from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import dedent
from typing import cast

from .catalog import COMMAND_CATALOG
from .manual_parser import catalog_coverage, extract_command_heads_from_file


def build_coverage_report(manual_path: str | Path, max_items: int = 40) -> str:
    manual_file = Path(manual_path)
    coverage = catalog_coverage(
        extract_command_heads_from_file(manual_file),
        (entry.path for entry in COMMAND_CATALOG),
    )

    ratio = cast(float, coverage["coverage_ratio"]) * 100.0
    missing = list(cast(tuple[str, ...], coverage["missing"]))[:max_items]
    extra = list(cast(tuple[str, ...], coverage["extra"]))[:max_items]

    lines = [
        "# Manual-Catalog Coverage Report",
        "",
        f"- Manual source: {manual_file}",
        f"- Manual command count: {coverage['manual_count']}",
        f"- Catalog command count: {coverage['catalog_count']}",
        f"- Covered count: {coverage['covered_count']}",
        f"- Coverage ratio: {ratio:.2f}%",
        "",
        "## Missing Commands (Manual but not Catalog)",
    ]

    if missing:
        lines.extend(f"- {item}" for item in missing)
    else:
        lines.append("- None")

    lines.extend(["", "## Extra Commands (Catalog but not Manual)"])
    if extra:
        lines.extend(f"- {item}" for item in extra)
    else:
        lines.append("- None")

    lines.extend(
        [
            "",
            dedent(
                """
                ## Notes

                - Values are normalized case-insensitively before comparison.
                - The parser extracts command heads from fenced code blocks in the manual markdown.
                - This report is intended as a progress metric, not a strict protocol conformance proof.
                """
            ).strip(),
            "",
        ]
    )

    return "\n".join(lines)


def write_coverage_report(output_path: str | Path, manual_path: str | Path, max_items: int = 40) -> Path:
    output_file = Path(output_path)
    content = build_coverage_report(manual_path=manual_path, max_items=max_items)
    output_file.write_text(content, encoding="utf-8")
    return output_file


def _build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a manual-vs-catalog coverage report.")
    parser.add_argument("--manual", required=True, help="Path to the cleaned markdown manual file")
    parser.add_argument("--output", required=True, help="Path to write the generated markdown report")
    parser.add_argument("--max-items", type=int, default=40, help="Maximum missing/extra items to include")
    return parser


def main() -> int:
    parser = _build_arg_parser()
    args = parser.parse_args()
    output_file = write_coverage_report(
        output_path=args.output,
        manual_path=args.manual,
        max_items=args.max_items,
    )
    print(f"Wrote coverage report: {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
