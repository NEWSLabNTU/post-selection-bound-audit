"""Server side of the handshake probe: the worker's real handshake, and nothing else.

Reads no data, writes no file, opens no request.  It proves that READY and GO cross real
ssh.exe, sshd and the remote shell in both directions before any extraction relies on it.
"""
from __future__ import annotations

import json
import sys
import time

import formal_scaleout_remote_worker_v11 as worker


def main():
    worker_sha = worker.sha256_file(worker.__file__)
    started = time.monotonic()
    try:
        worker.stdio_handshake(worker_sha)
    except worker.Refused as exc:
        print("REFUSED: %s" % exc, file=sys.stderr)
        return 2
    sys.stdout.buffer.write(worker.canonical({
        "schema": "skillformer_handshake_probe_result_v1", "go_accepted": True,
        "seconds_from_ready_to_go": time.monotonic() - started, "data_opened": False, "files_written": False}))
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
