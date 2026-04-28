from __future__ import annotations

import unittest
from pathlib import Path

from srs_ctc100.coverage_report import build_coverage_report


class CoverageReportTests(unittest.TestCase):
    def test_build_coverage_report_contains_metrics(self) -> None:
        manual = Path("CTC100_remote_programming_pages79_117_clean.md")
        report = build_coverage_report(manual)

        self.assertIn("# Manual-Catalog Coverage Report", report)
        self.assertIn("Manual command count:", report)
        self.assertIn("Catalog command count:", report)
        self.assertIn("Coverage ratio:", report)
        self.assertIn("## Missing Commands", report)
        self.assertIn("## Extra Commands", report)


if __name__ == "__main__":
    unittest.main()
