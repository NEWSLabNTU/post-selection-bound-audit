"""Future same-account lab helper. Validates all pending unsigned inputs before first write."""
import hashlib
import json
import os
import pickle
import re
import shutil
import stat
import sys
from pathlib import Path

PREFIX = Path("/home/thsxw/cl417_exposure/ab_shadow")
MAX_H5 = 1073741824
DYNAMIC = {"frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md", "frozen/formal_application.json",
           "frozen/frozen_h_manifest.jsonl", "frozen/frozen_roots.json", "job/job.json", "job/job_payload.json"}


def read_digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def inside(root, relative):
    sub = Path(relative)
    if sub.is_absolute() or ".." in sub.parts or not sub.parts:
        raise ValueError("invalid relative input")
    p = root / sub
    if p.resolve(strict=True) != p or not p.is_file():
        raise ValueError(f"source missing or noncanonical: {p}")
    return p


def checked(root, relative, expected):
    p = inside(root, relative)
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected) or read_digest(p) != expected:
        raise ValueError(f"source bytes differ: {relative}")
    return p


class PlainListing(pickle.Unpickler):
    def find_class(self, module, name):
        raise ValueError("fixture listing must contain plain Python data")


def fixed_listing(path, allowed_paths):
    if path.stat().st_size > 16777216:
        raise ValueError("synthetic listing exceeds its data bound")
    with path.open("rb") as f:
        result = PlainListing(f).load()
        if f.read(1):
            raise ValueError("unexpected bytes after fixture listing")
    if (not isinstance(result, dict) or not result
            or any(not isinstance(k, str) or not isinstance(v, dict) or v.get("h5_path") not in allowed_paths
                   for k, v in result.items())):
        raise ValueError("fixture H5 index refers outside its reviewed shadow paths")
    return result


def main(root, snapshot):
    attempt = os.environ["CL417_SHADOW_ATTEMPT"]
    if (root.parent != PREFIX or root.resolve(strict=True) != root or root.name != attempt
            or not re.fullmatch(r"cl417-ab-rehearsal-[a-z0-9-]+", attempt)):
        raise ValueError("unbound attempt root")
    receipt = json.loads(inside(root, "records/attempt_started.json").read_text())
    if receipt["attempt_id"] != attempt or receipt["uid"] != os.geteuid():
        raise ValueError("consumed attempt not owned by this instance")
    pins = checked(root, "control/code_pins.json", os.environ["CL417_SHADOW_CODE_PINS_SHA256"])
    plan = checked(root, "control/deploy_inputs.json", os.environ["CL417_SHADOW_DEPLOY_SHA256"])
    manifest = json.loads(plan.read_text())
    if (manifest["schema"], manifest["attempt_id"], manifest["scope"]) != ("cl417-shadow-deploy-v1", attempt, "approved-synthetic-only"):
        raise ValueError("formal shadow manifest pending")
    code = json.loads(pins.read_text())
    required = set(code) | DYNAMIC
    files = manifest["files"]
    if set(files) != required or any(files[name] != sha for name, sha in code.items()):
        raise ValueError("unchanged candidate program set/digests are required")
    staged = {name: checked(root, "staged/deploy/" + name, sha) for name, sha in files.items()}
    if not manifest["input_roots"]:
        raise ValueError("no frozen synthetic index")
    input_size = 0
    for row in manifest["input_roots"]:
        for k, prefix in (("h5", "fixtures/"), ("source_list", "fixtures/"), ("arm_list", "inputs/"), ("link", "inputs/")):
            if not row[k].startswith(prefix) or Path(row[k]).is_absolute() or ".." in Path(row[k]).parts:
                raise ValueError(f"invalid scope for {k}")
        h5 = inside(root, row["h5"])
        attr = h5.stat()
        input_size += attr.st_size
        if input_size > MAX_H5 or (attr.st_size, int(attr.st_mtime)) != (row["bytes"], row["mtime_seconds"]):
            raise ValueError("H5 size, time or total budget differs")
        checked(root, row["h5"], row["h5_sha256"])
        link = root / row["link"]
        if not link.is_symlink() or link.parent.resolve(strict=True) != link.parent or os.readlink(link) != str(h5):
            raise ValueError("arm H5 link differs")
        listings = {}
        for k in ("source_list", "arm_list"):
            listing = checked(root, row[k], row[k + "_sha256"])
            listings[k] = fixed_listing(listing, {str(h5), str(link)})
        if not set(listings["arm_list"]).issubset(listings["source_list"]):
            raise ValueError("arm index contains unknown synthetic records")
    checked(root, "inputs/frozen/frozen_h_manifest.jsonl", files["frozen/frozen_h_manifest.jsonl"])
    payload = json.loads(staged["job/job_payload.json"].read_text())
    target = root / "mx_shadow/code"
    runtime = root / "mx_shadow/runtime"
    if payload["deploy_dir"] != str(target) or payload["write_domain"] != str(runtime):
        raise ValueError("payload deploy or write domain is outside shadow")
    if [(run["id"], run["mode"]) for run in payload["runs"]] != [(attempt, "train")]:
        raise ValueError("payload must name one fresh shadow identity")
    expected_dirs = {str((root / row["link"]).parent) for row in manifest["input_roots"]}
    if {row["h5_dir"] for row in payload["roots"]} != expected_dirs:
        raise ValueError("payload roots must be in the shadow inputs")
    common = payload["common"]
    cache = Path(common["cache_path"])
    if common["use_cache"] is not True or not cache.is_relative_to(root / "inputs") or ".." in cache.parts:
        raise ValueError("payload must use the bound synthetic cache")
    mapping = common.get("h5_path_map")
    if mapping is not None and any(not Path(mapping[k]).is_relative_to(root) or ".." in Path(mapping[k]).parts
                                   for k in ("from_prefix", "to_prefix")):
        raise ValueError("H5 remapping must stay within the shadow")
    app = json.loads(staged["frozen/formal_application.json"].read_text())
    if len([row for row in app["runs"] if row.get("run_identity") == manifest["run_identity"]]) != 1:
        raise ValueError("reviewed shadow application identity is absent")
    if not str(manifest["run_identity"]).startswith(attempt):
        raise ValueError("application identity is outside this attempt")
    if not staged["frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"].stat().st_size:
        raise ValueError("approved shadow signing basis is absent")
    if target.parent.resolve(strict=True) != target.parent or target.exists() or runtime.exists():
        raise ValueError("paths must be unoccupied under the bound mount")
    if shutil.disk_usage(target.parent).free < 154294967296:
        raise ValueError("candidate output space changed before deployment")
    runtime.mkdir(mode=0o700)
    target.mkdir(mode=0o700)
    for directory in ("frozen", "configs", "logs", "job", "control"):
        (target / directory).mkdir(mode=0o700)
    for name, source in staged.items():
        dest = target / name
        with source.open("rb") as input_file, dest.open("xb") as output_file:
            shutil.copyfileobj(input_file, output_file)
        if read_digest(dest) != files[name]:
            raise ValueError(f"deployment differs: {name}")
        dest.chmod(stat.S_IRUSR)
    with (target / "job/start_gpu.txt").open("x") as f:
        f.write(snapshot + "\n")
    (target / "job/start_gpu.txt").chmod(stat.S_IRUSR)
    print(files["job/job_payload.json"], files["job/job.json"])


if __name__ == "__main__":
    try:
        main(Path(sys.argv[1]), sys.argv[2])
    except (KeyError, OSError, TypeError, ValueError) as exc:
        sys.exit(f"STOP: {exc}")
