"""Read-only discovery helpers for recording-scoped published caches.

These functions avoid a mutable dataset-global index.  They verify every
recording manifest before exposing paths and reject duplicate target IDs.
"""

from __future__ import annotations

import pickle
from pathlib import Path
from typing import Dict, Iterator

from .bounded_writer import StateMismatchStop, verify_published_recording


def _published_recordings(root: Path) -> Iterator[Path]:
    published = Path(root).resolve() / "published"
    if not published.is_dir():
        raise StateMismatchStop(f"missing published root: {published}")
    for recording in sorted(published.iterdir(), key=lambda p: p.name.encode("utf-8")):
        if recording.is_symlink() or not recording.is_dir():
            raise StateMismatchStop(f"unexpected published entry: {recording}")
        verify_published_recording(recording)
        yield recording


def load_unitraj_recording_indices(root: Path) -> Dict[str, dict]:
    """Merge immutable per-recording indices in memory for UniTraj loaders."""
    merged: Dict[str, dict] = {}
    published = (Path(root).resolve() / "published").resolve()
    for recording in _published_recordings(root):
        index_path = recording / "file_list.pkl"
        if not index_path.is_file() or index_path.is_symlink():
            raise StateMismatchStop(f"invalid recording index: {index_path}")
        with open(index_path, "rb") as handle:
            index = pickle.load(handle)
        if not isinstance(index, dict):
            raise StateMismatchStop(f"recording index is not a dict: {index_path}")
        for target_id, raw_info in index.items():
            if target_id in merged or not isinstance(raw_info, dict):
                raise StateMismatchStop(f"duplicate or invalid target id: {target_id!r}")
            info = dict(raw_info)
            h5_path = Path(info.get("h5_path", "")).resolve()
            try:
                h5_path.relative_to(published)
            except ValueError as exc:
                raise StateMismatchStop(f"HDF5 path escapes published root: {h5_path}") from exc
            if not h5_path.is_file() or h5_path.is_symlink():
                raise StateMismatchStop(f"missing HDF5 shard: {h5_path}")
            merged[target_id] = info
    return merged


def iter_scenarionet_recording_roots(root: Path) -> Iterator[Path]:
    """Yield verified recording roots consumable as separate ScenarioNet datasets."""
    for recording in _published_recordings(root):
        for required in ("dataset_summary.pkl", "dataset_mapping.pkl"):
            path = recording / required
            if not path.is_file() or path.is_symlink():
                raise StateMismatchStop(f"invalid ScenarioNet metadata: {path}")
        yield recording
