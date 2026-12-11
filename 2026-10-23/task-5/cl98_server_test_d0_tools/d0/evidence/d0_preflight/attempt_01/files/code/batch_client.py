#!/usr/bin/env python3
"""Unix-socket client for thin_batch_control; it never opens SQLite."""
from __future__ import annotations

import json
import socket
from pathlib import Path
from typing import Any, Mapping


class BatchClientError(RuntimeError):
    def __init__(self, code: str, message: str):
        super().__init__(f"{code}: {message}")
        self.code = code


class BatchClient:
    def __init__(self, endpoint: Path):
        self.endpoint = Path(endpoint)

    def call(self, op: str, **payload: Any) -> dict[str, Any]:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            sock.connect(str(self.endpoint))
            sock.sendall((json.dumps({"op": op, **payload}, sort_keys=True) + "\n").encode("utf-8"))
            with sock.makefile("rb") as handle:
                response = json.loads(handle.readline(1024 * 1024).decode("utf-8"))
        finally:
            sock.close()
        if not response.get("ok"):
            error = response.get("error", {})
            raise BatchClientError(str(error.get("code", "UNKNOWN")), str(error.get("message", "")))
        return dict(response["result"])
