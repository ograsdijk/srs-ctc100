from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum

from .errors import DeviceError


_ERROR_RE = re.compile(r"^\s*Error:\s*(.+?)\s*(?:\((?:assembly|runtime)\s+error\s+(-?\d+)\))?\s*$", re.IGNORECASE)
_HIGH_VERBOSE_RE = re.compile(r"^\s*([^=]+?)\s*=\s*(.+?)\s*$")


class VerboseMode(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(slots=True)
class ParsedResponse:
    raw: str
    value: str | None = None
    parameter: str | None = None


@dataclass(slots=True)
class StatusByte:
    raw: int
    requested_service: bool
    event_summary: bool
    message_available: bool
    error_available: bool
    alarm: bool


@dataclass(slots=True)
class SelfTestResult:
    dropped_count: int
    dropped_slot: int
    conversion_percent: int


def decode_status_byte(value: int) -> StatusByte:
    """Decode *STB? bitfield according to the CTC100 manual."""
    return StatusByte(
        raw=value,
        requested_service=bool(value & 0b0100_0000),
        event_summary=bool(value & 0b0010_0000),
        message_available=bool(value & 0b0001_0000),
        error_available=bool(value & 0b0000_0100),
        alarm=bool(value & 0b0000_0001),
    )


def parse_self_test_code(code: str | int) -> SelfTestResult:
    """Parse *TST? output (DDSPP) into a structured result."""
    text = str(code).strip()
    if not text.isdigit():
        raise ValueError(f"Invalid self-test code: {code!r}")

    padded = text.zfill(5)
    dropped_count = int(padded[0:2])
    dropped_slot = int(padded[2])
    rate_code = int(padded[3:5])

    # Manual format: 00 => 100%, 01 => 101%, 99 => 99%.
    conversion_percent = 100 + rate_code if rate_code <= 50 else rate_code

    return SelfTestResult(
        dropped_count=dropped_count,
        dropped_slot=dropped_slot,
        conversion_percent=conversion_percent,
    )


def parse_device_error(line: str) -> DeviceError | None:
    match = _ERROR_RE.match(line)
    if not match:
        return None

    message = match.group(1).strip()
    code_raw = match.group(2)
    code = int(code_raw) if code_raw is not None else None
    return DeviceError(message=message, code=code)


def parse_response_line(line: str, verbose: VerboseMode) -> ParsedResponse:
    """Parse one response line according to configured verbosity mode."""
    text = line.strip()

    error = parse_device_error(text)
    if error is not None:
        raise error

    if verbose is VerboseMode.HIGH:
        match = _HIGH_VERBOSE_RE.match(text)
        if match:
            return ParsedResponse(raw=text, parameter=match.group(1).strip(), value=match.group(2).strip())

    return ParsedResponse(raw=text, value=text)
