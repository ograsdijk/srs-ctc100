from __future__ import annotations

import unittest
from pathlib import Path

from srs_ctc100.catalog import COMMAND_CATALOG
from srs_ctc100.manual_parser import (
    canonicalize_command_name,
    catalog_coverage,
    extract_command_heads_from_file,
    normalize_command_head,
)


class ManualParserTests(unittest.TestCase):
    def test_normalize_command_head(self) -> None:
        self.assertEqual(normalize_command_head("Out1.PID.setpoint = 100"), "Out1.PID.setpoint")
        self.assertEqual(normalize_command_head("*IDN?"), "*IDN")
        self.assertEqual(normalize_command_head("system.com.verbose { Low, Medium, High }"), "system.com.verbose")
        self.assertIsNone(normalize_command_head(""))
        self.assertEqual(canonicalize_command_name("System.COM.Verbose"), "system.com.verbose")
        self.assertEqual(canonicalize_command_name("Out1.PID.Setpoint"), "channel.pid.setpoint")
        self.assertEqual(canonicalize_command_name("In1.alarm.output"), "channel.alarm.output")
        self.assertEqual(canonicalize_command_name("program.waitForRamp"), "waitforramp")
        self.assertEqual(canonicalize_command_name("pause.list"), "pause")
        self.assertEqual(canonicalize_command_name("system.com.rs-232"), "system.com.baud")

    def test_extract_command_heads_from_manual_file(self) -> None:
        manual = Path("CTC100_remote_programming_pages79_117_clean.md")
        self.assertTrue(manual.exists())

        commands = extract_command_heads_from_file(manual)
        self.assertGreater(len(commands), 70)

        expected_subset = {
            "*IDN",
            "*OPC",
            "*RST",
            "*TRG",
            "define",
            "run",
            "kill",
            "geterror",
            "system.com.verbose",
            "system.other.A/D",
            "Channel.PID.Setpoint",
            "Channel.Tune.Mode",
            "Channel.alarm.mode",
        }

        lowered = {cmd.lower() for cmd in commands}
        for item in expected_subset:
            self.assertIn(item.lower(), lowered)

    def test_catalog_coverage_snapshot(self) -> None:
        manual = Path("CTC100_remote_programming_pages79_117_clean.md")
        commands = extract_command_heads_from_file(manual)
        coverage = catalog_coverage(commands, (entry.path for entry in COMMAND_CATALOG))

        self.assertGreaterEqual(coverage["manual_count"], 70)
        self.assertGreaterEqual(coverage["catalog_count"], 60)
        self.assertGreaterEqual(int(coverage["covered_count"]), 25)
        # Guard against accidental large regressions in tracked coverage.
        self.assertGreaterEqual(float(coverage["coverage_ratio"]), 0.70)


if __name__ == "__main__":
    unittest.main()
