from __future__ import annotations

import unittest
from collections import deque
from pathlib import Path

from srs_ctc100.client import CTC100
from srs_ctc100.protocol import VerboseMode


class FakeTransport:
    def __init__(self, responses: list[str]) -> None:
        self.responses = deque(responses)
        self.writes: list[str] = []
        self.is_open = False

    def open(self) -> None:
        self.is_open = True

    def close(self) -> None:
        self.is_open = False

    def write_line(self, line: str) -> None:
        self.writes.append(line)

    def read_line(self) -> str:
        if not self.responses:
            raise RuntimeError("No fake responses left")
        return self.responses.popleft()

    def query_line(self, line: str) -> str:
        self.write_line(line)
        return self.read_line()


class ClientTests(unittest.TestCase):
    def test_identify(self) -> None:
        transport = FakeTransport(["SRS,CTC100,12345,1.0"])
        client = CTC100(transport=transport, verbose=VerboseMode.MEDIUM)
        client.connect()
        ident = client.identify()
        self.assertEqual(ident, "SRS,CTC100,12345,1.0")
        self.assertEqual(transport.writes, ["*IDN?"])

    def test_query_float(self) -> None:
        transport = FakeTransport(["37.5"])
        client = CTC100(transport=transport, verbose=VerboseMode.LOW)
        client.connect()
        value = client.get_channel_value("In1")
        self.assertAlmostEqual(value, 37.5)
        self.assertEqual(transport.writes, ["In1?"])

    def test_set_channel_value(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport=transport)
        client.connect()
        client.set_channel_value("Out1", 1.25)
        self.assertEqual(transport.writes, ["Out1 = 1.25"])

    def test_wait_for_operation_complete(self) -> None:
        transport = FakeTransport(["0", "0", "1"])
        client = CTC100(transport=transport)
        client.connect()
        done = client.wait_for_operation_complete(timeout_s=1.0, poll_s=0.0)
        self.assertTrue(done)
        self.assertEqual(transport.writes, ["*OPC?", "*OPC?", "*OPC?"])

    def test_macro_helpers(self) -> None:
        transport = FakeTransport(["MacroA,MacroB", "print hello"])
        client = CTC100(transport=transport)
        client.connect()

        macros = client.list_macros()
        self.assertEqual(macros, ["MacroA", "MacroB"])

        macro_text = client.get_macro_text("MacroA")
        self.assertEqual(macro_text, "print hello")

        client.purge_macros()
        self.assertEqual(transport.writes, ["*LMC?", '*GMC? "MacroA"', "*PMC"])

    def test_wait_for_ramp_complete(self) -> None:
        transport = FakeTransport(["10.0", "50.0", "50.0", "50.0"])
        client = CTC100(transport=transport)
        client.connect()

        done = client.wait_for_ramp_complete("Out1", timeout_s=1.0, poll_s=0.0)
        self.assertTrue(done)
        self.assertEqual(
            transport.writes,
            [
                "Out1.PID.RampT?",
                "Out1.PID.Setpoint?",
                "Out1.PID.RampT?",
                "Out1.PID.Setpoint?",
            ],
        )

    def test_wait_for_tune_complete(self) -> None:
        transport = FakeTransport(["Step", "Off"])
        client = CTC100(transport=transport)
        client.connect()

        done = client.wait_for_tune_complete("Out1", timeout_s=1.0, poll_s=0.0)
        self.assertTrue(done)
        self.assertEqual(transport.writes, ["Out1.Tune.Mode?", "Out1.Tune.Mode?"])

    def test_output_snapshot(self) -> None:
        transport = FakeTransport([
            "In1,Out1",
            "C,W",
            "20.0,1.5",
        ])
        client = CTC100(transport=transport)
        client.connect()

        snapshot = client.get_output_snapshot()
        self.assertEqual(
            snapshot,
            {
                "In1": {"value": "20.0", "unit": "C"},
                "Out1": {"value": "1.5", "unit": "W"},
            },
        )

    def test_supported_commands_by_category(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport=transport)
        grouped = client.supported_commands_by_category()
        self.assertIn("ieee488", grouped)
        self.assertIn("channel.pid", grouped)
        self.assertTrue(any(path == "*IDN" for path in grouped["ieee488"]))

    def test_manual_catalog_coverage(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport=transport)
        manual_file = Path("CTC100_remote_programming_pages79_117_clean.md")
        coverage = client.manual_catalog_coverage(manual_file)
        self.assertGreaterEqual(int(coverage["manual_count"]), 70)
        self.assertGreaterEqual(float(coverage["coverage_ratio"]), 0.35)

    def test_decoded_status_byte(self) -> None:
        transport = FakeTransport(["117"])
        client = CTC100(transport=transport)
        decoded = client.get_status_byte_decoded()
        self.assertTrue(decoded.requested_service)
        self.assertTrue(decoded.event_summary)
        self.assertTrue(decoded.message_available)
        self.assertTrue(decoded.error_available)
        self.assertTrue(decoded.alarm)

    def test_self_test_result(self) -> None:
        transport = FakeTransport(["13400"])
        client = CTC100(transport=transport)
        parsed = client.self_test_result()
        self.assertEqual(parsed.dropped_count, 13)
        self.assertEqual(parsed.dropped_slot, 4)
        self.assertEqual(parsed.conversion_percent, 100)


if __name__ == "__main__":
    unittest.main()
