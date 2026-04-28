from __future__ import annotations

import unittest
from collections import deque

from srs_ctc100.client import CTC100
from srs_ctc100.enums import AlarmMode, AlarmRelay, FlowControl, PIDMode, TuneMode, TuneType, VerboseSetting


class FakeTransport:
    def __init__(self, responses: list[str]) -> None:
        self.responses = deque(responses)
        self.writes: list[str] = []

    def open(self) -> None:
        return None

    def close(self) -> None:
        return None

    def write_line(self, line: str) -> None:
        self.writes.append(line)

    def read_line(self) -> str:
        if not self.responses:
            raise RuntimeError("No fake responses left")
        return self.responses.popleft()

    def query_line(self, line: str) -> str:
        self.writes.append(line)
        return self.read_line()


class ApiNamespaceTests(unittest.TestCase):
    def test_system_set_and_query(self) -> None:
        transport = FakeTransport(["High"])
        client = CTC100(transport)
        client.system.set("COM.Verbose", "High")
        value = client.system.query("COM.Verbose")
        self.assertEqual(value, "High")
        self.assertEqual(
            transport.writes,
            ["System.COM.Verbose = High", "System.COM.Verbose?"],
        )

    def test_typed_system_methods(self) -> None:
        transport = FakeTransport(["9600", "23", "100 ms"])
        client = CTC100(transport)

        client.system.set_baud(9600)
        baud = client.system.baud()
        client.system.set_ip_port(23)
        ip_port = client.system.ip_port()
        client.system.set_ad_rate("100 ms")
        ad_rate = client.system.ad_rate()

        self.assertEqual((baud, ip_port, ad_rate), (9600, 23, "100 ms"))
        self.assertEqual(
            transport.writes,
            [
                "System.COM.Baud = 9600",
                "System.COM.Baud?",
                "System.IP.Port = 23",
                "System.IP.Port?",
                'System.Other.A/D rate = "100 ms"',
                "System.Other.A/D rate?",
            ],
        )

    def test_system_enum_arguments(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport)

        client.system.set_verbose(VerboseSetting.HIGH)
        client.system.set_flow_control(FlowControl.RTS_CTS)

        self.assertEqual(
            transport.writes,
            [
                "System.COM.Verbose = High",
                "System.COM.Flow ctl = RTS/CTS",
            ],
        )

    def test_program_define_macro(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport)
        client.program.define("Hello", 'print "world"')
        self.assertEqual(transport.writes, ['define Hello, "print ""world"""'])

    def test_program_methods(self) -> None:
        transport = FakeTransport(["no errors"])
        client = CTC100(transport)

        client.program.delete("Hello")
        client.program.delete_all()
        client.program.set_runtime_name("Run1")
        client.program.print_message("hello world")
        client.program.popup("check")
        client.program.popup_close()
        client.program.portholdoff(True)
        client.program.wait_for_sample()
        err = client.program.get_error()

        self.assertEqual(err, "no errors")
        self.assertEqual(
            transport.writes,
            [
                "delete Hello",
                "delete.all",
                "name Run1",
                'print "hello world"',
                "popup check",
                "popup.close",
                "portholdoff on",
                "waitForSample",
                "geterror",
            ],
        )

    def test_channel_pid_setpoint(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport)
        out1 = client.channel("Out 1")
        out1.pid.set("Setpoint", 42.5)
        self.assertEqual(transport.writes, ["Out1.PID.Setpoint = 42.5"])

    def test_outputs_helpers(self) -> None:
        transport = FakeTransport([
            "In1,Out1,V1",
            "C,W,",
            "3.2,1.1,0.0",
        ])
        client = CTC100(transport)
        self.assertEqual(client.get_output_names(), ["In1", "Out1", "V1"])
        self.assertEqual(client.get_output_units(), ["C", "W", ""])
        self.assertEqual(client.get_output_values(), ["3.2", "1.1", "0.0"])

    def test_supported_commands_non_empty(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport)
        catalog = client.supported_commands()
        self.assertGreater(len(catalog), 20)

    def test_typed_pid_controller(self) -> None:
        transport = FakeTransport(["On", "1.0", "0.1", "0.01"])
        client = CTC100(transport)
        pid = client.channel("Out1").pid

        mode = pid.mode()
        self.assertEqual(mode, "On")

        gains = pid.gains()
        self.assertEqual(gains, (1.0, 0.1, 0.01))

        pid.set_setpoint(123.4)
        pid.set_gains(2.0, 0.2, 0.02)

        self.assertEqual(
            transport.writes,
            [
                "Out1.PID.Mode?",
                "Out1.PID.P?",
                "Out1.PID.I?",
                "Out1.PID.D?",
                "Out1.PID.Setpoint = 123.4",
                "Out1.PID.P = 2.0",
                "Out1.PID.I = 0.2",
                "Out1.PID.D = 0.02",
            ],
        )

    def test_typed_tune_alarm_cal_controllers(self) -> None:
        transport = FakeTransport(["8"])
        client = CTC100(transport)
        channel = client.channel("In1")

        channel.tune.set_mode(TuneMode.STEP)
        channel.tune.set_type(TuneType.MODERATE)
        channel.alarm.set_limits(1.0, 10.0)
        channel.alarm.set_mode(AlarmMode.LEVEL)
        channel.alarm.set_relay(AlarmRelay.A)
        mask = channel.alarm.mask()
        self.assertEqual(mask, 8)
        channel.cal.set_type("Custom")
        channel.cal.set_gain_offset(1.1, -0.2)

        self.assertEqual(
            transport.writes,
            [
                "In1.Tune.Mode = Step",
                "In1.Tune.Type = Moderate",
                "In1.alarm.min = 1.0",
                "In1.alarm.max = 10.0",
                "In1.alarm.mode = Level",
                "In1.alarm.relay = A",
                "In1.alarm.mask?",
                "In1.cal.Type = Custom",
                "In1.cal.Gain = 1.1",
                "In1.cal.Offset = -0.2",
            ],
        )

    def test_pid_enum_argument(self) -> None:
        transport = FakeTransport([])
        client = CTC100(transport)
        pid = client.channel("Out1").pid
        pid.set_mode(PIDMode.ON)
        self.assertEqual(transport.writes, ["Out1.PID.Mode = On"])


if __name__ == "__main__":
    unittest.main()
