from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..errors import TransportError
from .base import Transport


@dataclass(slots=True)
class GpibTransport(Transport):
    resource_name: str
    timeout_ms: int = 3000

    _resource_manager: Any | None = None
    _resource: Any | None = None

    def open(self) -> None:
        try:
            import pyvisa  # type: ignore
        except ImportError as exc:
            raise TransportError("pyvisa is required for GpibTransport") from exc

        try:
            manager = pyvisa.ResourceManager()
            resource = manager.open_resource(self.resource_name)
            resource.timeout = self.timeout_ms
            self._resource_manager = manager
            self._resource = resource
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to open GPIB resource {self.resource_name}: {exc}") from exc

    def close(self) -> None:
        if self._resource is not None:
            try:
                self._resource.close()
            except Exception as exc:  # pragma: no cover
                raise TransportError(f"Failed to close GPIB resource {self.resource_name}: {exc}") from exc
            finally:
                self._resource = None

        if self._resource_manager is not None:
            try:
                self._resource_manager.close()
            except Exception as exc:  # pragma: no cover
                raise TransportError(f"Failed to close VISA manager: {exc}") from exc
            finally:
                self._resource_manager = None

    def write_line(self, line: str) -> None:
        if self._resource is None:
            raise TransportError("GPIB transport is not open")
        try:
            self._resource.write(line)
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to write to GPIB resource {self.resource_name}: {exc}") from exc

    def read_line(self) -> str:
        if self._resource is None:
            raise TransportError("GPIB transport is not open")
        try:
            return str(self._resource.read()).strip("\r\n")
        except Exception as exc:  # pragma: no cover
            raise TransportError(f"Failed to read from GPIB resource {self.resource_name}: {exc}") from exc
