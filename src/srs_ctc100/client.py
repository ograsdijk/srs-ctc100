from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from types import TracebackType

from .api import ChannelNamespace, IEEE488Namespace, ProgramNamespace, SystemNamespace
from .catalog import COMMAND_CATALOG, CommandSpec
from .errors import ProtocolError
from .manual_parser import catalog_coverage, extract_command_heads_from_file
from .protocol import (
    ParsedResponse,
    SelfTestResult,
    StatusByte,
    VerboseMode,
    decode_status_byte,
    parse_response_line,
    parse_self_test_code,
)
from .transport import Transport


@dataclass(slots=True)
class CTC100:
    transport: Transport
    verbose: VerboseMode = VerboseMode.MEDIUM

    @property
    def system(self) -> SystemNamespace:
        return SystemNamespace(self, "System")

    @property
    def program(self) -> ProgramNamespace:
        return ProgramNamespace(self, "")

    @property
    def ieee488(self) -> IEEE488Namespace:
        return IEEE488Namespace(self)

    def connect(self) -> None:
        self.transport.open()

    def close(self) -> None:
        self.transport.close()

    def __enter__(self) -> "CTC100":
        self.connect()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()

    def _query(self, command: str) -> ParsedResponse:
        raw = self.transport.query_line(command)
        return parse_response_line(raw, self.verbose)

    def _write(self, command: str) -> None:
        self.transport.write_line(command)

    def identify(self) -> str:
        return self.ieee488.idn()

    def set_verbose(self, mode: VerboseMode) -> None:
        self.system.set("COM.Verbose", mode.value.title())
        self.verbose = mode

    def get_status_byte(self) -> int:
        return self.ieee488.stb()

    def get_status_byte_decoded(self) -> StatusByte:
        return decode_status_byte(self.get_status_byte())

    def query_float(self, command: str) -> float:
        value = self._query(command).value
        if value is None:
            raise ProtocolError(f"Missing value in response for: {command}")
        return float(value)

    def query_string(self, command: str) -> str:
        value = self._query(command).value
        if value is None:
            raise ProtocolError(f"Missing value in response for: {command}")
        return value

    def execute(self, command: str) -> None:
        self._write(command)

    def get_error(self) -> str:
        return self.program.get_error()

    def get_channel_value(self, channel: str) -> float:
        return self.query_float(f"{channel}?")

    def set_channel_value(self, channel: str, value: float) -> None:
        self.execute(f"{channel} = {value}")

    def wait_for_operation_complete(self, timeout_s: float = 120.0, poll_s: float = 0.2) -> bool:
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            value = self.ieee488.opc_query()
            if value.strip() == "1":
                return True
            time.sleep(poll_s)
        return False

    def description(self) -> str:
        return self.query_string("description")

    def get_output_values(self) -> list[str]:
        raw = self.query_string("getOutput")
        return [part.strip() for part in raw.split(",")]

    def get_output_names(self) -> list[str]:
        raw = self.query_string("getOutput.names")
        return [part.strip() for part in raw.split(",")]

    def get_output_units(self) -> list[str]:
        raw = self.query_string("getOutput.units")
        return [part.strip() for part in raw.split(",")]

    def get_output_snapshot(self) -> dict[str, dict[str, str]]:
        names = self.get_output_names()
        units = self.get_output_units()
        values = self.get_output_values()

        if not (len(names) == len(units) == len(values)):
            raise ProtocolError(
                "Output snapshot fields have inconsistent lengths: "
                f"names={len(names)} units={len(units)} values={len(values)}"
            )

        snapshot: dict[str, dict[str, str]] = {}
        for name, unit, value in zip(names, units, values, strict=True):
            snapshot[name] = {"value": value, "unit": unit}
        return snapshot

    def output_enable(self, enabled: bool) -> None:
        self.execute(f"outputEnable {'on' if enabled else 'off'}")

    def channel(self, channel_name: str) -> ChannelNamespace:
        normalized = channel_name.replace(" ", "")
        if not normalized:
            raise ProtocolError("Channel name cannot be empty")
        return ChannelNamespace(self, normalized)

    def supported_commands(self) -> tuple[CommandSpec, ...]:
        return COMMAND_CATALOG

    def supported_commands_by_category(self) -> dict[str, list[str]]:
        grouped: dict[str, list[str]] = {}
        for spec in COMMAND_CATALOG:
            grouped.setdefault(spec.category, []).append(spec.path)

        for paths in grouped.values():
            paths.sort(key=str.lower)
        return dict(sorted(grouped.items(), key=lambda item: item[0].lower()))

    def manual_catalog_coverage(self, manual_path: str | Path) -> dict[str, object]:
        manual_commands = extract_command_heads_from_file(manual_path)
        return catalog_coverage(manual_commands, (entry.path for entry in COMMAND_CATALOG))

    def trigger(self) -> None:
        self.ieee488.trg()

    def reset(self) -> None:
        self.ieee488.rst()

    def self_test_code(self) -> str:
        return self.ieee488.tst()

    def self_test_result(self) -> SelfTestResult:
        return parse_self_test_code(self.self_test_code())

    def list_macros(self) -> list[str]:
        raw = self.query_string("*LMC?")
        if raw.strip() == "":
            return []
        return [name.strip() for name in raw.split(",") if name.strip()]

    def get_macro_text(self, macro_name: str) -> str:
        safe_name = macro_name.replace('"', '""')
        return self.query_string(f"*GMC? \"{safe_name}\"")

    def purge_macros(self) -> None:
        self.execute("*PMC")

    def define_startup_macro(self, macro_content: str) -> None:
        escaped = macro_content.replace('"', '""')
        self.execute(f"define Startup(\"{escaped}\")")

    def wait_for_ramp_complete(self, channel_name: str, timeout_s: float = 600.0, poll_s: float = 0.5) -> bool:
        channel = self.channel(channel_name)
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            ramp_t = channel.pid.query_float("RampT")
            setpoint = channel.pid.query_float("Setpoint")
            if ramp_t == setpoint:
                return True
            time.sleep(poll_s)
        return False

    def wait_for_tune_complete(self, channel_name: str, timeout_s: float = 900.0, poll_s: float = 1.0) -> bool:
        channel = self.channel(channel_name)
        deadline = time.monotonic() + timeout_s
        while time.monotonic() < deadline:
            mode = channel.tune.query("Mode").strip().lower()
            if mode == "off":
                return True
            time.sleep(poll_s)
        return False
