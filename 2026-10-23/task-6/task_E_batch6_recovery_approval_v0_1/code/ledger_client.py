#!/usr/bin/env python3
"""Socket-only client; deliberately contains no SQLite import or ledger write path."""
from __future__ import annotations

import json
import socket
from pathlib import Path
from typing import Any, Mapping


class LedgerClientError(RuntimeError):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code


class LedgerClient:
    def __init__(self, endpoint: Mapping[str, Any]):
        self.endpoint = dict(endpoint)

    @classmethod
    def from_config(cls, path: Path) -> "LedgerClient":
        raw = json.loads(Path(path).read_text(encoding="utf-8"))
        return cls(raw["endpoint"])

    def call(self, op: str, **payload: Any) -> dict[str, Any]:
        kind = self.endpoint["kind"]
        sock = socket.socket(socket.AF_UNIX if kind == "unix" else socket.AF_INET, socket.SOCK_STREAM)
        try:
            if kind == "unix":
                sock.connect(str(self.endpoint["path"]))
            else:
                sock.connect((str(self.endpoint.get("host", "127.0.0.1")), int(self.endpoint["port"])))
            sock.sendall((json.dumps({"op": op, **payload}, sort_keys=True) + "\n").encode("utf-8"))
            with sock.makefile("rb") as handle:
                response = json.loads(handle.readline(1024 * 1024).decode("utf-8"))
        finally:
            sock.close()
        if not response.get("ok"):
            error = response.get("error", {})
            raise LedgerClientError(str(error.get("code", "UNKNOWN")), str(error.get("message", "")))
        return dict(response["result"])

    def reserve(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("reserve", **kwargs)

    def extend(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("extend", **kwargs)

    def authorize_write(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("authorize_write", **kwargs)

    def commit(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("commit", **kwargs)

    def hold(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("hold", **kwargs)

    def close_held(self, **kwargs: Any) -> dict[str, Any]:
        return self.call("close_held", **kwargs)

    def status(self) -> dict[str, Any]:
        return self.call("status")
