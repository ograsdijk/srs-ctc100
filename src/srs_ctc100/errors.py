from __future__ import annotations

from dataclasses import dataclass


class CTC100Error(Exception):
    """Base exception for all driver errors."""


class TransportError(CTC100Error):
    """Raised when an underlying transport operation fails."""


class ProtocolError(CTC100Error):
    """Raised for malformed or unexpected protocol responses."""


@dataclass(slots=True)
class DeviceError(CTC100Error):
    """Raised when the device reports an assembly/runtime error."""

    message: str
    code: int | None = None

    def __str__(self) -> str:
        if self.code is None:
            return self.message
        return f"{self.message} (code {self.code})"
