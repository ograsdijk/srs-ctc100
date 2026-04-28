from __future__ import annotations

import unittest

from srs_ctc100.catalog import COMMAND_CATALOG


class CatalogTests(unittest.TestCase):
    def test_paths_are_unique(self) -> None:
        paths = [entry.path for entry in COMMAND_CATALOG]
        self.assertEqual(len(paths), len(set(paths)))

    def test_core_commands_exist(self) -> None:
        paths = {entry.path.lower() for entry in COMMAND_CATALOG}
        required = {
            "*IDN",
            "*OPC",
            "*RST",
            "*STB",
            "description",
            "getOutput",
            "getOutput.names",
            "system.com.verbose",
            "define",
            "kill.all",
            "Channel.PID.Setpoint",
            "Channel.Tune.Mode",
            "Channel.alarm.mode",
            "Channel.cal.Type",
        }
        self.assertTrue({item.lower() for item in required}.issubset(paths))

    def test_categories_are_present(self) -> None:
        categories = {entry.category for entry in COMMAND_CATALOG}
        self.assertIn("ieee488", categories)
        self.assertIn("program", categories)
        self.assertIn("system", categories)
        self.assertIn("channel", categories)
        self.assertIn("channel.pid", categories)


if __name__ == "__main__":
    unittest.main()
