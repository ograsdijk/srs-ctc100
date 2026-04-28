from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import TransportError
from .base import Transport


@dataclass(slots=True)
class SerialTransport(Transport):
    port: str
    baudrate: int = 115200
    timeout: float = 1.0
    line_ending: str = "\r\n"

    _serial: Any | None = None

    def open(self) -> None:
        try:
            import serial  # type: ignore
        except ImportError as exc:
            raise TransportError("pyserial is required for SerialTransport") from exc

        try:
            instance = serial.Serial(port=self.port, baudrate=self.baudrate, timeout=self.timeout)
            self._serial = instance
        except Exception as exc:  # pragma: no cover - depends on host serial stack
            raise TransportError(f"Failed to open serial port {self.port}: {exc}") from exc

    def close(self) -> None:
        if self._serial is None:
            return
        try:
            self._serial.close()
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to close serial port {self.port}: {exc}") from exc
        finally:
            self._serial = None

    def write_line(self, line: str) -> None:
        if self._serial is None:
            raise TransportError("Serial transport is not open")
        data = (line + self.line_ending).encode("ascii")
        try:
            self._serial.write(data)
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to write to serial port {self.port}: {exc}") from exc

    def read_line(self) -> str:
        if self._serial is None:
            raise TransportError("Serial transport is not open")
        try:
            raw = self._serial.readline()
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to read from serial port {self.port}: {exc}") from exc
        if not raw:
            raise TransportError("Timed out waiting for serial response")
        return raw.decode("ascii", errors="replace").strip("\r\n")
