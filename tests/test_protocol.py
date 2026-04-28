from __future__ import annotations

import unittest

from srs_ctc100.errors import DeviceError
from srs_ctc100.protocol import (
    VerboseMode,
    decode_status_byte,
    parse_device_error,
    parse_response_line,
    parse_self_test_code,
)


class ProtocolParsingTests(unittest.TestCase):
    def test_parse_device_error_with_code(self) -> None:
        err = parse_device_error('Error: "xyz" is not a valid instruction (assembly error -113)')
        self.assertIsNotNone(err)
        assert err is not None
        self.assertEqual(err.code, -113)
        self.assertIn("not a valid instruction", err.message)

    def test_parse_device_error_without_code(self) -> None:
        err = parse_device_error("Error: something happened")
        self.assertIsNotNone(err)
        assert err is not None
        self.assertIsNone(err.code)
        self.assertEqual(err.message, "something happened")

    def test_parse_high_verbose_value(self) -> None:
        response = parse_response_line("Out1.Value = 37.4722", VerboseMode.HIGH)
        self.assertEqual(response.parameter, "Out1.Value")
        self.assertEqual(response.value, "37.4722")

    def test_parse_low_verbose_value(self) -> None:
        response = parse_response_line("37.4722", VerboseMode.LOW)
        self.assertIsNone(response.parameter)
        self.assertEqual(response.value, "37.4722")

    def test_error_line_raises(self) -> None:
        with self.assertRaises(DeviceError):
            parse_response_line('Error: "xyz" is not a valid instruction (assembly error -113)', VerboseMode.MEDIUM)

    def test_decode_status_byte(self) -> None:
        decoded = decode_status_byte(0b0111_0101)
        self.assertTrue(decoded.requested_service)
        self.assertTrue(decoded.event_summary)
        self.assertTrue(decoded.message_available)
        self.assertTrue(decoded.error_available)
        self.assertTrue(decoded.alarm)

    def test_parse_self_test_code(self) -> None:
        parsed = parse_self_test_code("13400")
        self.assertEqual(parsed.dropped_count, 13)
        self.assertEqual(parsed.dropped_slot, 4)
        self.assertEqual(parsed.conversion_percent, 100)

    def test_parse_self_test_code_offset(self) -> None:
        parsed = parse_self_test_code("00001")
        self.assertEqual(parsed.conversion_percent, 101)


if __name__ == "__main__":
    unittest.main()
