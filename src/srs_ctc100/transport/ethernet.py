from __future__ import annotations

import socket
from dataclasses import dataclass

from ..errors import TransportError
from .base import Transport


@dataclass(slots=True)
class EthernetTransport(Transport):
    host: str
    port: int = 23
    timeout: float = 3.0
    line_ending: str = "\r\n"

    _socket: socket.socket | None = None

    def open(self) -> None:
        try:
            sock = socket.create_connection((self.host, self.port), timeout=self.timeout)
        except OSError as exc:
            raise TransportError(f"Failed to connect to {self.host}:{self.port}: {exc}") from exc
        sock.settimeout(self.timeout)
        self._socket = sock

    def close(self) -> None:
        if self._socket is None:
            return
        try:
            self._socket.close()
        except OSError as exc:  # pragma: no cover
            raise TransportError(f"Failed to close socket: {exc}") from exc
        finally:
            self._socket = None

    def write_line(self, line: str) -> None:
        if self._socket is None:
            raise TransportError("Ethernet transport is not open")
        data = (line + self.line_ending).encode("ascii")
        try:
            self._socket.sendall(data)
        except OSError as exc:  # pragma: no cover
            raise TransportError(f"Failed to write to {self.host}:{self.port}: {exc}") from exc

    def read_line(self) -> str:
        if self._socket is None:
            raise TransportError("Ethernet transport is not open")

        chunks: list[bytes] = []
        while True:
            try:
                chunk = self._socket.recv(1)
            except OSError as exc:  # pragma: no cover
                raise TransportError(f"Failed to read from {self.host}:{self.port}: {exc}") from exc
            if not chunk:
                break
            chunks.append(chunk)
            if chunk == b"\n":
                break

        if not chunks:
            raise TransportError("Timed out waiting for socket response")

        return b"".join(chunks).decode("ascii", errors="replace").strip("\r\n")
