"""Check W12 static prerequisites without opening the H5."""

import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile


def verified_bytes(path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("SHA-256 mismatch")
    return raw


def require_refusal(operation, expected_exception, message):
    try:
        operation()
    except expected_exception as exc:
        if message in str(exc):
            return
        raise
    raise ValueError("negative case unexpectedly passed")


def group_names(groups):
    if any(not isinstance(group, str) or not group.strip() for group in groups):
        raise ValueError("empty group")
    if len(set(groups)) != len(groups):
        raise ValueError("duplicate group")


def h5_stat(path):
    info = os.stat(path)
    if not stat.S_ISREG(info.st_mode) or not os.access(path, os.R_OK):
        raise ValueError("not a readable regular file")
    return {
        "bytes": info.st_size,
        "mtime_ns": info.st_mtime_ns,
        "mtime_utc": datetime.fromtimestamp(info.st_mtime, timezone.utc).isoformat(),
    }


def check_binding(binding, other, size, scratch, common, cache_build, worker_env):
    system = binding["system"]
    labels = binding["labels"]
    print(f"{system} P1", flush=True)
    unlock = verified_bytes(labels["unlock_path"], labels["unlock_sha256"])
    require_refusal(lambda: verified_bytes(labels["unlock_path"], other["labels"]["unlock_sha256"]),
                    ValueError, "SHA-256 mismatch")

    print(f"{system} P2", flush=True)
    token = json.loads(unlock.decode("utf-8"))
    if not Path(token["registration_path"]).is_absolute():
        raise ValueError("registration_path is not absolute")
    gate = common.check_split("dev", "scoring", token)
    phrase = token["phrase"]
    bad = dict(token, phrase=("X" if phrase[0] != "X" else "Y") + phrase[1:])
    require_refusal(lambda: common.check_split("dev", "scoring", bad), common.BlindRefused,
                    "unlock does not match purpose/registration")

    print(f"{system} P3", flush=True)
    inputs = binding["inputs"]
    name = "eval_windows.csv"
    raw = verified_bytes(Path(inputs["features_dir"]) / name, inputs["features_files"][name])
    windows = [row["window_id"] for row in csv.DictReader(io.StringIO(raw.decode("utf-8")))]
    if len(windows) != size or len(set(windows)) != size:
        raise ValueError("unexpected evaluation window count or duplicate window ID")
    cache = inputs["cache_dir"]
    _, index = cache_build.cache_index(cache)
    groups = []
    for wid in windows:
        metadata, _ = cache_build.load_window(cache, dict(index[wid], npz_file=None))
        groups.append(metadata.get("h5_group"))
    group_names(groups)
    for replacement, reason in (("", "empty group"), (groups[1], "duplicate group")):
        require_refusal(lambda: group_names([replacement, *groups[1:]]), ValueError, reason)

    print(f"{system} P4", flush=True)
    with tempfile.TemporaryDirectory(dir=scratch, prefix=f"s{system}_") as root:
        env = worker_env(binding, root, system)
        workdir = Path(root) / "private"
        for path in (env["HOME"], env["TMPDIR"], env["XDG_CACHE_HOME"]):
            Path(path).mkdir(parents=True, exist_ok=True)
        versions = subprocess.check_output(
            [sys.executable, "-I", "-B", "-c",
             "import json,h5py; print(json.dumps([h5py.__version__, h5py.version.hdf5_version]))"],
            cwd=workdir, env=env, text=True,
        )
        h5py, hdf5 = json.loads(versions)
        file_info = h5_stat(labels["h5_path"])
        require_refusal(lambda: h5_stat(workdir / "absent.h5"), FileNotFoundError, "")
    return {
        "system": system, "P1": "PASS", "P2": "PASS", "P3": "PASS", "P4": "PASS",
        "negative_cases": {"P1": "other_digest_refused", "P2": "phrase_refused",
                           "P3": "empty_and_duplicate_refused", "P4": "absent_path_refused"},
        "registration_absolute": True, "registration_sha256": gate["registration_sha256"],
        "window_source": name, "unique_nonempty_groups": len(groups), "python": sys.executable,
        "h5py": h5py, "hdf5": hdf5, "h5_regular_readable": True, "h5_stat": file_info,
    }


def main(code, binding_dir, scratch, count, *digests):
    sys.path[:0] = [code, str(Path(code) / "frozen/cl131")]
    from cl131 import cache_build, common
    from cl449.supervisor import _worker_env

    bindings = []
    for system, digest in zip((20261006, 20261007, 20261008), digests):
        path = Path(binding_dir) / f"cl977_s{system}.json"
        binding = json.loads(verified_bytes(path, digest).decode("utf-8"))
        if binding["system"] != system or binding["labels"]["kind"] != "real":
            raise ValueError("binding identity mismatch")
        bindings.append(binding)
    for i, binding in enumerate(bindings):
        row = check_binding(binding, bindings[(i + 1) % len(bindings)], int(count), scratch,
                            common, cache_build, _worker_env)
        print("RESULT " + json.dumps(row, sort_keys=True), flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
