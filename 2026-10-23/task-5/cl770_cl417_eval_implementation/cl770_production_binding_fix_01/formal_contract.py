"""Filesystem, release and one-purpose contracts for the production draft."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat

ROOT = Path(__file__).resolve().parent
PURPOSE = {"f3": "minimum_usability_gate", "scoring": "scoring"}
PHASES = {"model_smoke", "identity", "f3", "scoring", "offline_reconcile", "decision", "terminal", "p6_final"}
FIELDS = ["center_gt_trajs", "center_gt_trajs_mask"]


def check(value, reason):
    if not value:
        raise ValueError(reason)


def sha(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{64}", value) is not None


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else digest_stream(stream)


def digest_stream(stream):
    h = hashlib.sha256()
    for data in iter(lambda: stream.read(1024 * 1024), b""):
        h.update(data)
    return h.hexdigest()


def real(value, directory=False, readonly=False):
    path = Path(value)
    check(path.is_absolute() and path.resolve(strict=True) == path and not path.is_symlink(), "path identity differs")
    check(not re.search(r"(^|[/_.-])(confirmation|sealed\d*)([/_.-]|$)", str(path), re.I), "closed split")
    info = path.stat()
    check(stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode), "path type differs")
    if readonly:
        check(os.statvfs(path).f_flag & os.ST_RDONLY, "approved input projection is not mounted read-only")
    return path


def pinned(ref, *, under=None, readonly=False):
    check(isinstance(ref, dict) and set(ref) == {"path", "sha256"} and sha(ref["sha256"]), "pin incomplete")
    path = real(ref["path"], readonly=readonly)
    check(under is None or path.is_relative_to(under), "pin is outside admitted root")
    check(digest(path) == ref["sha256"], "pinned bytes differ")
    return path


def json_pin(ref, **roles):
    return json.loads(pinned(ref, **roles).read_bytes())


def private_dir(value):
    path = real(value, directory=True)
    info = path.stat()
    check(info.st_uid == os.getuid() and stat.S_IMODE(info.st_mode) == 0o700, "private directory required")
    return path


def disjoint(paths):
    check(all(not a.is_relative_to(b) and not b.is_relative_to(a)
              for n, a in enumerate(paths) for b in paths[n+1:]), "read/write/registry roots overlap")


def check_package(expected):
    lock = pinned({"path": str(ROOT / "PRODUCTION_SOURCE_LOCK_r3.json"), "sha256": expected})
    data = json.loads(lock.read_bytes())
    for name, proof in data["sources"].items():
        relative = Path(name)
        check(not relative.is_absolute() and ".." not in relative.parts and relative.as_posix() == name
              and "fixtures/" not in name, "package source identity differs")
        # The digest-bound source namespace is separate from input data splits.
        path = ROOT / relative
        check(path.is_relative_to(ROOT) and path.resolve(strict=True) == path and not path.is_symlink()
              and path.is_file(), "package source identity differs")
        check(sha(proof["sha256"]) and digest(path) == proof["sha256"], "package source digest differs")
    for folder in ("amendment01", "upstream/cl131_post_seed2_tools/tools/cl131"):
        expected_py = {name for name in data["sources"] if name.rpartition("/")[0] == folder and name.endswith(".py")}
        actual_py = {p.relative_to(ROOT).as_posix() for p in (ROOT / folder).glob("*.py")}
        check(expected_py == actual_py, "unbound Python module in an active package")
    return {Path(name).name: row["sha256"] for name, row in data["sources"].items() if name.startswith("amendment01/")}


def approved_site(site_ref, op_ref, source_sha):
    check(os.name == "posix" and os.uname().nodename.split(".")[0] == "newslab-server-241", "target host differs")
    site = json_pin(site_ref, readonly=True)
    check(site["schema"] == "cl417-production-site-v1" and site["status"] == "approved_for_bound_operations"
          and site["uid"] == os.getuid() and site["source_lock_sha256"] == source_sha, "site authority differs")
    control = real(site["control_root"], directory=True, readonly=True)
    check(pinned(site_ref, under=control, readonly=True), "site path differs")
    op = json_pin(op_ref, under=control, readonly=True)
    check(op["schema"] == "cl417-production-operation-v1" and op["status"] == "approved_for_one_operation"
          and op["site_sha256"] == site_ref["sha256"] and op["phase"] in PHASES
          and isinstance(op["operation_id"], str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}", op["operation_id"])
          and type(op["timeout_seconds"]) is int and op["timeout_seconds"] > 0,
          "operation approval missing or wrong")
    check(op["phase"] not in PURPOSE or op["purpose"] == PURPOSE[op["phase"]], "purpose differs")
    output = private_dir(site["output_root"])
    registry = private_dir(site["fixed_registry"])
    # Phase admission resolves only the roles it will use. In particular, the
    # model smoke does not touch the dev truth or scene roots.
    inputs = [Path(p) for p in site["input_roots"]]
    check(all(p.is_absolute() and os.path.normpath(str(p)) == str(p) for p in inputs), "input root syntax differs")
    roots = [control, output, registry, ROOT, *inputs]
    disjoint(roots)
    return site, op, control, output, registry


def p6(phase, manifest_ref, proof_ref, local_ref, control):
    baseline = json_pin(manifest_ref, under=control, readonly=True)
    proof = json_pin(proof_ref, under=control, readonly=True)
    check(baseline["schema"] == "cl417-p6-three-location-list-v1" and baseline["entries"], "P6 official baseline missing")
    locations = ("pc", "243", "private_repository")
    check(proof["schema"] == "cl417-p6-comparison-v1" and proof["phase"] == phase
          and proof["baseline_sha256"] == manifest_ref["sha256"] and proof["status"] == "pass"
          and set(proof["locations"]) == set(locations), "P6 comparison authority differs")
    for loc in locations:
        location = proof["locations"][loc]
        expected = [row for row in baseline["entries"] if row["location"] == loc]
        check(expected and location["entries"] == expected and sha(location["original_receipt_sha256"]),
              "P6 path/size/hash/protection comparison incomplete")
    current = json_pin(local_ref, under=control, readonly=True)
    check(current["schema"] == "cl417-p6-local-projections-v1" and current["entries"], "241 protected projection witness missing")
    for item in current["entries"]:
        # The list is expected to contain manifests or read-only metadata projections.
        check(item["role"] == "protection_metadata", "P6 would open an unadmitted payload")
        pinned(item["pin"], under=control, readonly=True)
    return proof_ref["sha256"]


class HistoricalFiles:
    """Only preapproved, label-free files enter the model/identity cache contract."""

    def __init__(self, root, manifest):
        self.root = real(root, directory=True, readonly=True)
        self.members = manifest
        check(self.members and all(isinstance(k, str) and not Path(k).is_absolute() and ".." not in Path(k).parts
                                   and (Path(k).suffix in {".json", ".jsonl", ".csv", ".txt", ".npz", ".npy"}
                                        or k.endswith(".csv.gz")) and sha(v)
                                   for k, v in self.members.items()), "label-free member list differs")
        self.checked = set()

    def file(self, name):
        check(name in self.members, "unlisted label-free member")
        path = self.root / name
        if name not in self.checked:
            pinned({"path": str(path), "sha256": self.members[name]}, under=self.root, readonly=True)
            self.checked.add(name)
        return path

    def directory(self, name):
        path = real(self.root / name, directory=True, readonly=True)
        check(path.is_relative_to(self.root), "label-free directory escapes")
        return path

    def verify_cache(self):
        head = self.file("cache/HEADER.json")
        index = self.file("cache/WINDOWS.jsonl")
        rows = [json.loads(line) for line in index.read_text(encoding="utf-8").splitlines()]
        check(rows and len({r["window_id"] for r in rows}) == len(rows), "cache coverage is ambiguous")
        for row in rows:
            for role, sha_key in (("meta_file", "meta_sha256"), ("npz_file", "npz_sha256")):
                name = row.get(role)
                if name is not None:
                    file = self.file("cache/" + name)
                    check(self.members[file.relative_to(self.root).as_posix()] == row[sha_key], "cache shard pin differs")
        return head, rows


def stat_token(info):
    return {name: getattr(info, name) for name in ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns")}
