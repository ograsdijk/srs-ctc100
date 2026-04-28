from __future__ import annotations

from enum import Enum


class FlowControl(str, Enum):
    NONE = "None"
    RTS_CTS = "RTS/CTS"


class VerboseSetting(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class PIDMode(str, Enum):
    OFF = "Off"
    ON = "On"
    FOLLOW = "Follow"


class TuneMode(str, Enum):
    OFF = "Off"
    AUTO = "Auto"
    STEP = "Step"
    RELAY = "Relay"


class TuneType(str, Enum):
    CONSERVATIVE = "Cons"
    MODERATE = "Moderate"
    AGGRESSIVE = "Aggr"
    AUTO = "Auto"


class AlarmMode(str, Enum):
    OFF = "Off"
    LEVEL = "Level"
    RATE_PER_S = "Rate /s"


class AlarmRelay(str, Enum):
    NONE = "None"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
