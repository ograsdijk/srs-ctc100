from __future__ import annotations

from typing import Protocol


class Transport(Protocol):
    """Line-oriented transport interface for CTC100 communication."""

    def open(self) -> None:
        ...

    def close(self) -> None:
        ...

    def write_line(self, line: str) -> None:
        ...

    def read_line(self) -> str:
        ...

    def query_line(self, line: str) -> str:
        self.write_line(line)
        return self.read_line()
