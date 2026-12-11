"""Read trusted existing pickle caches directly; never call NuplanDataset."""
from collections import Counter
from copy import deepcopy
import hashlib
import importlib
import io
from pathlib import Path
import pickle
import zlib

from .common import file_record, sha, token


class _DiscardedMapMetadata:
    """Inert local replacement; no SDK import, IO, or native constructor."""
    __slots__ = ()

    def __new__(cls, *args, **kwargs):
        return object.__new__(cls)

    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        # State values still pass through the restricted unpickler first.
        # Unknown globals in state therefore remain rejected.
        pass


class MetadataCacheUnpickler(pickle.Unpickler):
    """Restore metadata; discard two known map classes without loading the SDK."""
    allowed = {
        ("builtins", "set"), ("builtins", "frozenset"), ("builtins", "slice"),
        ("builtins", "complex"), ("collections", "OrderedDict"),
        ("numpy", "ndarray"), ("numpy", "dtype"),
        ("numpy.core.multiarray", "_reconstruct"), ("numpy.core.multiarray", "scalar"),
        ("numpy._core.multiarray", "_reconstruct"), ("numpy._core.multiarray", "scalar"),
        ("numpy.core.numeric", "_frombuffer"), ("numpy._core.numeric", "_frombuffer"),
    }
    discarded_maps = {
        ("nuplan.common.maps.nuplan_map.nuplan_map", "NuPlanMap"),
        ("nuplan.database.maps_db.gpkg_mapsdb", "GPKGMapsDB"),
    }

    def __init__(self, file, discarded_native_types=None):
        super().__init__(file)
        self.discarded_native_types = (discarded_native_types
                                       if discarded_native_types is not None else set())

    def find_class(self, module, name):
        if (module, name) in self.discarded_maps:
            self.discarded_native_types.add(module + "." + name)
            return _DiscardedMapMetadata
        if (module, name) not in self.allowed:
            raise pickle.UnpicklingError("Cache object requires unsupported native restoration: %s.%s" % (module, name))
        return getattr(importlib.import_module(module), name)


def metadata_load(file, discarded_native_types=None):
    return MetadataCacheUnpickler(file, discarded_native_types).load()


def trajectory_hash(value):
    import numpy as np
    a = np.asarray(value, dtype="<f4")
    if a.ndim != 2 or a.shape[1] < 2 or not np.isfinite(a[..., :2]).all():
        raise ValueError("Expected finite [T,D>=2] trajectory")
    a = np.ascontiguousarray(a[..., :2])
    return hashlib.sha256(str(a.shape).encode() + a.tobytes()).hexdigest()


def inspect_cache(path, prior_records=(), progress=None):
    def report(message):
        if progress is not None:
            progress(message)
    report("Cache fingerprint: " + str(path))
    result = file_record(path)
    result.update(historical_checkpoint_binding="unknown", status="missing", rows=[],
                  discarded_native_types=[])
    if not result["exists"]:
        report("Cache missing: " + str(path))
        return result
    discarded_types = set()
    try:
        previous = next((c for c in prior_records if c.get("sha256") == result["sha256"]
                         and c.get("status") == "read" and isinstance(c.get("rows"), list)), None)
        if previous is not None:
            # Reuse only byte-identical, previously audited cache contents.
            # This avoids importing native map/SDK objects during unpickling.
            rows = deepcopy(previous["rows"])
            if previous.get("count") != len(rows):
                raise ValueError("Prior cache row count differs from its audit")
            for row in rows:
                row["scenario_token"] = token(row["scenario_token"])
            result.update(status="read", count=len(rows), rows=rows,
                          extraction_method="reused_prior_rows_after_exact_file_sha256_match",
                          prior_audit_path=previous.get("path"), prior_cache_sha256=previous["sha256"])
            if sha(path) != result["sha256"]:
                raise ValueError("Cache changed while reusing prior audit metadata")
            report("Cache metadata reused: %s | %s rows; SHA256 unchanged" % (path, len(rows)))
            return result
        report("Cache decoding (new or changed bytes): " + str(path))
        with Path(path).open("rb") as f:
            mappings = metadata_load(f, discarded_types)
        report("Cache container loaded: %s | %s rows" % (path, len(mappings) if isinstance(mappings, (list, tuple)) else "unknown"))
        if not isinstance(mappings, (list, tuple)):
            raise ValueError("Cache must contain a list/tuple of mappings")
        for index, row in enumerate(mappings):
            if index == 0 or (index + 1) % 100 == 0:
                report("Cache rows: %s | %s/%s" % (path, index + 1, len(mappings)))
            if isinstance(row, bytes):
                row = metadata_load(io.BytesIO(zlib.decompress(row)), discarded_types)
            if not isinstance(row, dict):
                raise ValueError("Expected mapping row at " + str(index))
            key = row.get("scenario_token", row.get("token"))
            if key is None:
                raise ValueError("Missing scenario token at " + str(index))
            result["rows"].append({"index": index, "scenario_token": token(key),
                                   "trajectory_sha256": trajectory_hash(row["labels"]) if "labels" in row else None})
        if sha(path) != result["sha256"]:
            raise ValueError("Cache changed during audit")
        result.update(status="read", count=len(result["rows"]),
                      extraction_method=("metadata_only_map_objects_discarded"
                                         if discarded_types else "decoded_current_cache"))
    except Exception as exc:
        result.update(status="unreadable", error=type(exc).__name__ + ": " + str(exc))
    result["discarded_native_types"] = sorted(discarded_types)
    report("Cache complete: %s | %s" % (path, result["status"]))
    return result


def inspect_vae_array(path, caches):
    import numpy as np
    result = file_record(path)
    result.update(status="missing", historical_vae_binding="unknown")
    if not result["exists"]:
        return result
    try:
        a = np.load(path, mmap_mode="r", allow_pickle=False)
        if a.ndim != 3 or a.shape[2] < 2:
            raise ValueError("Expected [trajectories,T,D>=2]")
        hashes = Counter(trajectory_hash(row) for row in a)
        result.update(status="read", shape=list(a.shape), dtype=str(a.dtype),
                      duplicate_trajectory_hashes=sum(v - 1 for v in hashes.values()),
                      current_cache_label_matches={c["path"]: sum(
                          r["trajectory_sha256"] in hashes for r in c["rows"])
                          for c in caches if c["status"] == "read"},
                      note="Matching XY trajectories is not matching scenario identities, nor proof this array trained the VAE weights.")
        if sha(path) != result["sha256"]:
            raise ValueError("Trajectory array changed during audit")
    except Exception as exc:
        result.update(status="unreadable", error=type(exc).__name__ + ": " + str(exc))
    return result
