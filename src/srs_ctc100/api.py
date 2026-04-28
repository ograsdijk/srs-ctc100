from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING


def _quote_if_needed(value: str) -> str:
    escaped = value.replace('"', '""')
    if value == "":
        return "\"\""
    if any(ch.isspace() for ch in value) or "," in value or '"' in value:
        return f'"{escaped}"'
    return escaped


def format_argument(value: object) -> str:
    if isinstance(value, Enum):
        return format_argument(value.value)
    if isinstance(value, bool):
        return "on" if value else "off"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        return _quote_if_needed(value)
    raise TypeError(f"Unsupported argument type: {type(value)!r}")


@dataclass(slots=True)
class CommandNamespace:
    client: "CTC100"
    prefix: str

    def _path(self, name: str | None = None) -> str:
        if not name:
            return self.prefix
        if not self.prefix:
            return name
        return f"{self.prefix}.{name}"

    def query(self, name: str) -> str:
        return self.client.query_string(f"{self._path(name)}?")

    def query_float(self, name: str) -> float:
        return self.client.query_float(f"{self._path(name)}?")

    def set(self, name: str, value: object) -> None:
        self.client.execute(f"{self._path(name)} = {format_argument(value)}")

    def increment(self, name: str, amount: int | float) -> None:
        self.client.execute(f"{self._path(name)} += {amount}")

    def list(self, name: str | None = None) -> str:
        return self.client.query_string(f"{self._path(name)}.list")

    def help(self, name: str) -> str:
        return self.client.query_string(f"{self._path(name)}.help")

    def invoke(self, name: str, *args: object) -> None:
        path = self._path(name)
        if args:
            rendered = ", ".join(format_argument(arg) for arg in args)
            self.client.execute(f"{path} {rendered}")
            return
        self.client.execute(path)


@dataclass(slots=True)
class PIDController(CommandNamespace):
    def mode(self) -> str:
        return self.query("Mode")

    def set_mode(self, mode: str) -> None:
        self.set("Mode", mode)

    def input_channel(self) -> str:
        return self.query("Input")

    def set_input_channel(self, channel_name: str) -> None:
        self.set("Input", channel_name)

    def setpoint(self) -> float:
        return self.query_float("Setpoint")

    def set_setpoint(self, value: float) -> None:
        self.set("Setpoint", value)

    def ramp_rate(self) -> float:
        return self.query_float("Ramp")

    def set_ramp_rate(self, value: float) -> None:
        self.set("Ramp", value)

    def ramp_target(self) -> float:
        return self.query_float("RampT")

    def gains(self) -> tuple[float, float, float]:
        return (
            self.query_float("P"),
            self.query_float("I"),
            self.query_float("D"),
        )

    def set_gains(self, p: float, i: float, d: float) -> None:
        self.set("P", p)
        self.set("I", i)
        self.set("D", d)


@dataclass(slots=True)
class TuneController(CommandNamespace):
    def mode(self) -> str:
        return self.query("Mode")

    def set_mode(self, mode: str) -> None:
        self.set("Mode", mode)

    def set_type(self, tune_type: str) -> None:
        self.set("Type", tune_type)

    def set_lag(self, seconds: float) -> None:
        self.set("Lag", seconds)

    def set_step_y(self, value: float) -> None:
        self.set("StepY", value)


@dataclass(slots=True)
class AlarmController(CommandNamespace):
    def set_limits(self, minimum: float, maximum: float) -> None:
        self.set("min", minimum)
        self.set("max", maximum)

    def set_mode(self, mode: str) -> None:
        self.set("mode", mode)

    def set_lag(self, seconds: float) -> None:
        self.set("lag", seconds)

    def set_relay(self, relay_name: str) -> None:
        self.set("relay", relay_name)

    def set_sound(self, sound: str) -> None:
        self.set("sound", sound)

    def associate_output(self, channel_name: str) -> None:
        self.set("output", channel_name)

    def mask(self) -> int:
        return int(float(self.query("mask")))


@dataclass(slots=True)
class CalibrationController(CommandNamespace):
    def set_type(self, cal_type: str) -> None:
        self.set("Type", cal_type)

    def set_gain_offset(self, gain: float, offset: float) -> None:
        self.set("Gain", gain)
        self.set("Offset", offset)

    def set_custom_coefficients(self, a: float, b: float, c: float, r0: float) -> None:
        self.set("A", a)
        self.set("B", b)
        self.set("C", c)
        self.set("R0", r0)


@dataclass(slots=True)
class ChannelNamespace(CommandNamespace):
    @property
    def pid(self) -> PIDController:
        return PIDController(self.client, f"{self.prefix}.PID")

    @property
    def tune(self) -> TuneController:
        return TuneController(self.client, f"{self.prefix}.Tune")

    @property
    def alarm(self) -> AlarmController:
        return AlarmController(self.client, f"{self.prefix}.alarm")

    @property
    def cal(self) -> CalibrationController:
        return CalibrationController(self.client, f"{self.prefix}.cal")

    def value(self) -> float:
        return self.client.query_float(f"{self.prefix}?")

    def set_value(self, value: float) -> None:
        self.client.execute(f"{self.prefix} = {value}")

    def off(self) -> None:
        self.client.execute(f"{self.prefix}.Off")


@dataclass(slots=True)
class IEEE488Namespace:
    client: "CTC100"

    def _query(self, command: str) -> str:
        return self.client.query_string(command)

    def _exec(self, command: str) -> None:
        self.client.execute(command)

    def idn(self) -> str:
        return self._query("*IDN?")

    def opc(self) -> None:
        self._exec("*OPC")

    def opc_query(self) -> str:
        return self._query("*OPC?")

    def rst(self) -> None:
        self._exec("*RST")

    def stb(self) -> int:
        return int(float(self._query("*STB?")))

    def trg(self) -> None:
        self._exec("*TRG")

    def tst(self) -> str:
        return self._query("*TST?")

    def ese(self, value: int) -> None:
        self._exec(f"*ESE {value}")

    def ese_query(self) -> int:
        return int(float(self._query("*ESE?")))

    def sre(self, value: int) -> None:
        self._exec(f"*SRE {value}")

    def sre_query(self) -> int:
        return int(float(self._query("*SRE?")))


@dataclass(slots=True)
class ProgramNamespace(CommandNamespace):
    def define(self, macro_name: str, macro_content: str) -> None:
        self.client.execute(f"define {format_argument(macro_name)}, {format_argument(macro_content)}")

    def run(self, macro_content: str) -> None:
        self.client.execute(f"run {format_argument(macro_content)}")

    def kill(self, runtime_name: str) -> None:
        self.client.execute(f"kill {format_argument(runtime_name)}")

    def kill_all(self) -> None:
        self.client.execute("kill.all")

    def clear_errors(self) -> None:
        self.client.execute("clearerrors")

    def delete(self, macro_name: str) -> None:
        self.client.execute(f"delete {format_argument(macro_name)}")

    def delete_all(self) -> None:
        self.client.execute("delete.all")

    def set_runtime_name(self, runtime_name: str) -> None:
        self.client.execute(f"name {format_argument(runtime_name)}")

    def print_message(self, message: str) -> None:
        self.client.execute(f"print {format_argument(message)}")

    def popup(self, message: str) -> None:
        self.client.execute(f"popup {format_argument(message)}")

    def popup_close(self) -> None:
        self.client.execute("popup.close")

    def portholdoff(self, enabled: bool) -> None:
        self.client.execute(f"portholdoff {'on' if enabled else 'off'}")

    def standby(self) -> None:
        self.client.execute("standby")

    def wait_for_sample(self) -> None:
        self.client.execute("waitForSample")

    def wait_for_tune(self) -> None:
        self.client.execute("waitForTune")

    def wait_for_ramp_instruction(self) -> None:
        self.client.execute("waitForRamp")

    def get_error(self) -> str:
        return self.client.query_string("geterror")

    def wait_for_ramp(self, timeout_s: float = 300.0, poll_s: float = 0.5) -> bool:
        return self.client.wait_for_operation_complete(timeout_s=timeout_s, poll_s=poll_s)


@dataclass(slots=True)
class SystemNamespace(CommandNamespace):
    def set_baud(self, baud: int) -> None:
        self.set("COM.Baud", baud)

    def baud(self) -> int:
        return int(float(self.query("COM.Baud")))

    def set_flow_control(self, mode: str) -> None:
        self.set("COM.Flow ctl", mode)

    def flow_control(self) -> str:
        return self.query("COM.Flow ctl")

    def set_verbose(self, mode: str) -> None:
        self.set("COM.Verbose", mode)

    def verbose(self) -> str:
        return self.query("COM.Verbose")

    def set_display_units(self, units: str) -> None:
        self.set("Display.Units", units)

    def display_units(self) -> str:
        return self.query("Display.Units")

    def set_display_figures(self, figures: int) -> None:
        self.set("Display.Figures", figures)

    def set_ip_address(self, address: str) -> None:
        self.set("IP.Address", address)

    def ip_address(self) -> str:
        return self.query("IP.Address")

    def set_ip_port(self, port: int) -> None:
        self.set("IP.Port", port)

    def ip_port(self) -> int:
        return int(float(self.query("IP.Port")))

    def set_ip_timeout_minutes(self, minutes: float) -> None:
        self.set("IP.Timeout", minutes)

    def set_ad_rate(self, value: str) -> None:
        self.set("Other.A/D rate", value)

    def ad_rate(self) -> str:
        return self.query("Other.A/D rate")

    def reset(self, scope: str) -> None:
        self.set("Other.reset", scope)

    def set_log_interval(self, interval: str) -> None:
        self.set("log.interval", interval)

    def log_interval(self) -> str:
        return self.query("log.interval")


if TYPE_CHECKING:
    from .client import CTC100
