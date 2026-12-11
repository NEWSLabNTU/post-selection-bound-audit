#!/usr/bin/env python3
"""Connection surface for the unchanged native UniTraj H5 writer used by D/E."""
from __future__ import annotations

import hashlib
from pathlib import Path

from ledger_client import LedgerClient
from reservation_semantics_v1 import ReservationSizing, reservation_for_logical_limit


def tree_allocated_bytes(root: Path) -> int:
    total = 0
    if not root.exists():
        return 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise RuntimeError(f"symlink forbidden in controlled task root: {path}")
        stat = path.stat()
        blocks = getattr(stat, "st_blocks", None)
        total += int(blocks * 512 if blocks is not None else stat.st_size)
    return total


def sha256_manifest(root: Path) -> str:
    h = hashlib.sha256()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        h.update(path.relative_to(root).as_posix().encode("utf-8") + b"\0")
        with path.open("rb") as handle:
            for block in iter(lambda: handle.read(1024 * 1024), b""):
                h.update(block)
    return h.hexdigest()


class LedgerBackedWriterSession:
    """Guard to call before/after each native writer chunk.

    It does not modify UniTraj records or select targets.  If the next chunk no
    longer fits, ``EXTENSION_REQUIRED`` is raised before that chunk is started;
    the caller must separately request and receive an extension.
    """
    def __init__(self, client: LedgerClient, token: str, task_root: Path,
                 allocation_quantum: int = 4096, per_artifact_margin: int = 65536):
        self.client = client
        self.token = token
        self.task_root = task_root.resolve()
        self.quantum = int(allocation_quantum)
        self.margin = int(per_artifact_margin)

    def reservation_sizing(self, expected_next_logical_bytes: int) -> ReservationSizing:
        """Size one logical writer upper bound without conflating byte domains."""
        return reservation_for_logical_limit(
            logical_limit_bytes=expected_next_logical_bytes,
            allocation_quantum_bytes=self.quantum,
            artifact_margin_bytes=self.margin,
        )

    def before_chunk(self, expected_next_logical_bytes: int) -> dict:
        sizing = self.reservation_sizing(expected_next_logical_bytes)
        return self.client.authorize_write(
            token=self.token,
            actual_written_bytes=tree_allocated_bytes(self.task_root),
            next_write_bytes=sizing.reservation_bytes,
        )

    def checkpoint(self) -> dict:
        return self.client.authorize_write(
            token=self.token, actual_written_bytes=tree_allocated_bytes(self.task_root), next_write_bytes=0
        )

    def request_extension(self, additional_bytes: int) -> dict:
        return self.client.extend(token=self.token, additional_bytes=int(additional_bytes))

    def commit(self) -> dict:
        actual = tree_allocated_bytes(self.task_root)
        self.checkpoint()
        return self.client.commit(
            token=self.token, actual_allocated_bytes=actual,
            artifact_path=str(self.task_root), sha256=sha256_manifest(self.task_root),
        )

    def hold(self, reason: str) -> dict:
        return self.client.hold(
            token=self.token, actual_written_bytes=tree_allocated_bytes(self.task_root), reason=reason
        )
