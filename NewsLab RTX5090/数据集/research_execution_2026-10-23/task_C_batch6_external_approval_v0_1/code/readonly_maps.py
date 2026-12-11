"""Hash-bound local/vector compatibility. Never grants a source write.

Only the reviewed GPKGMapsDB.__init__ directory ensure is replaced by a
read-only assertion. No SDK file is edited, no os/audit global is relaxed.
Baseline capture hashes current files; it is NOT historical integrity proof.
"""
from __future__ import annotations
import argparse
import functools
import hashlib
import importlib
import json
import os
import stat
import sys
import time
import types
from pathlib import Path

SCHEMA = "task-c-readonly-local-maps-v1"
VERSION = "nuplan-maps-v1.0"
SDK = "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/"
SOURCES = {
    "nuplan.database.maps_db.gpkg_mapsdb": (SDK+"nuplan-devkit/nuplan/database/maps_db/gpkg_mapsdb.py", "f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1"),
    "nuplan.database.common.blob_store.creator": (SDK+"nuplan-devkit/nuplan/database/common/blob_store/creator.py", "5002e1ff5d234a7d73e2d7cdd80eb12b272a443998bc4e61a603e59734c547c7"),
    "nuplan.database.common.blob_store.local_store": (SDK+"nuplan-devkit/nuplan/database/common/blob_store/local_store.py", "6ec6d7d97b617997dfad808fc78f75f18439b11edfaaf65da1c61128f04155a6"),
    "nuplan.database.common.blob_store.blob_store": (SDK+"nuplan-devkit/nuplan/database/common/blob_store/blob_store.py", "23849d120d8bded44d9b5bda15037d1f8cf999173c916ec3eea7973b82a47009"),
    "nuplan.common.maps.nuplan_map.nuplan_map": (SDK+"nuplan-devkit/nuplan/common/maps/nuplan_map/nuplan_map.py", "d6552e031ce786ceebd41ba8bdb99244aafe5c3f75a5ec5dba7e4396c16dcb3f"),
    "nuplan.common.maps.nuplan_map.map_factory": (SDK+"nuplan-devkit/nuplan/common/maps/nuplan_map/map_factory.py", "b8373566478cead45d780d3c0832a27b2e5f0291bf2f756a8248c4cdbbdaaa03"),
    "scenarionet.converter.nuplan.utils": (SDK+"ScenarioNet/scenarionet/converter/nuplan/utils.py", "70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e"),
    "scenarionet.converter.nuplan.block_utils.route_utils": (SDK+"ScenarioNet/scenarionet/converter/nuplan/block_utils/route_utils.py", "9fcd808b973c24944a96eea7df9bca6fb38f6b88566c863ab995146ac805161a"),
}
LOCATIONS = {"sg-one-north", "us-ma-boston", "us-nv-las-vegas-strip", "us-pa-pittsburgh-hazelwood"}
METADATA_SHA = "b9c0a62335dded8b25e634bc63e3f271908b6f4f803398f0250ef7769facc504"


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(4 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def real_path(value):
    p = Path(value)
    if not p.is_absolute() or any(x.is_symlink() for x in (p, *p.parents)):
        raise RuntimeError("maps binding requires absolute, non-symlink paths")
    if p.resolve(strict=True) != p:
        raise RuntimeError("maps path is not canonical")
    return p


def identity(st):
    return {k: getattr(st, "st_"+k) for k in ("dev", "ino", "mode", "size", "mtime_ns", "ctime_ns")}


def observe_file(path, full_hash):
    p = real_path(path)
    before = p.lstat()
    if not stat.S_ISREG(before.st_mode) or before.st_size <= 0:
        raise RuntimeError("maps/source file is not nonempty regular file: " + str(p))
    # O_NOFOLLOW when available; verify the opened object as well as path.
    fd = os.open(p, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0))
    with os.fdopen(fd, "rb") as stream:
        if identity(os.fstat(stream.fileno())) != identity(before):
            raise RuntimeError("file identity changed at read open")
        h = hashlib.sha256() if full_hash else None
        if h is not None:
            for chunk in iter(lambda: stream.read(4 << 20), b""):
                h.update(chunk)
        if identity(os.fstat(stream.fileno())) != identity(before):
            raise RuntimeError("file changed during read")
    if identity(p.lstat()) != identity(before):
        raise RuntimeError("file changed after read")
    result = {"path": str(p), "identity": identity(before)}
    if h is not None:
        result["sha256"] = h.hexdigest()
    return result


def observe_dir(path):
    p = real_path(path)
    st = p.lstat()
    if not stat.S_ISDIR(st.st_mode):
        raise RuntimeError("pre-existing real directory required: " + str(p))
    return {"path": str(p), "identity": identity(st)}


def check_sources():
    out = {}
    for module, (path, sha) in SOURCES.items():
        observed = observe_file(path, True)
        if observed["sha256"] != sha:
            raise RuntimeError("unreviewed SDK source: " + module)
        out[module] = {"path": path, "sha256": sha}
    return out


def check_mode(*, explicit=False):
    # Read only two nonsecret selectors, never a credential or URL variable.
    store, cache = os.environ.get("NUPLAN_DATA_STORE"), os.environ.get("NUPLAN_CACHE_FROM_S3")
    if store not in (("local",) if explicit else (None, "local")):
        raise RuntimeError("NUPLAN_DATA_STORE must be explicitly local in worker")
    if cache not in (("false",) if explicit else (None, "false")):
        raise RuntimeError("NUPLAN_CACHE_FROM_S3 must be false; no remote/cache fallback")


def capture_baseline(map_root):
    """Reads only source maps. Caller must save output outside source map root."""
    check_mode()
    sources = check_sources()
    root = real_path(map_root)
    directory = observe_dir(root / ".maplocks")
    meta = observe_file(root / (VERSION+".json"), True)
    if meta["sha256"] != METADATA_SHA:
        raise RuntimeError("unreviewed map-version JSON")
    metadata = json.loads(Path(meta["path"]).read_text(encoding="utf-8"))
    if set(metadata) != LOCATIONS:
        raise RuntimeError("exact four map locations required")
    files = []
    for location in sorted(LOCATIONS):
        version = metadata[location]["version"]
        if not isinstance(version, str) or not version or "/" in version or "\\" in version or version in (".", ".."):
            raise RuntimeError("invalid map location version")
        files.append(observe_file(root / location / version / "map.gpkg", True))
    return {"schema": SCHEMA, "production_authorized": False, "store": "local", "cache_from_s3": False,
        "map_root": str(root), "map_version": VERSION, "sources": sources, "metadata": meta,
        "maplocks": directory, "maps": files, "captured_unix_ns": time.time_ns(),
        "scope": "CURRENT_READONLY_BASELINE_NOT_HISTORICAL_SHA_PROOF"}


def validate(binding, map_root, *, full_hash=False, explicit=False):
    check_mode(explicit=explicit)
    policy_path = real_path(binding["path"])
    if digest(policy_path) != binding["sha256"]:
        raise RuntimeError("readonly map policy hash mismatch")
    p = json.loads(policy_path.read_text(encoding="utf-8"))
    if (p.get("schema") != SCHEMA or p.get("map_version") != VERSION or p.get("store") != "local"
        or p.get("cache_from_s3") is not False or p.get("production_authorized") is not False
        or p.get("scope") != "CURRENT_READONLY_BASELINE_NOT_HISTORICAL_SHA_PROOF"):
        raise RuntimeError("readonly map contract/mode mismatch")
    root = real_path(map_root)
    if str(root) != p["map_root"] or p["sources"] != check_sources():
        raise RuntimeError("map root or source binding mismatch")
    if observe_dir(root / ".maplocks") != p["maplocks"]:
        raise RuntimeError("maplocks directory identity changed")
    meta = observe_file(root / (VERSION+".json"), True)
    if meta != p["metadata"] or meta["sha256"] != METADATA_SHA:
        raise RuntimeError("map-version JSON binding changed")
    metadata = json.loads(Path(meta["path"]).read_text(encoding="utf-8"))
    if set(metadata) != LOCATIONS:
        raise RuntimeError("map locations mismatch")
    expected = [str(root / loc / metadata[loc]["version"] / "map.gpkg") for loc in sorted(LOCATIONS)]
    if [f["path"] for f in p["maps"]] != expected:
        raise RuntimeError("four exact GPKG paths/order required")
    for f in p["maps"]:
        sha = f.get("sha256", "")
        if len(sha) != 64 or any(c not in "0123456789abcdef" for c in sha):
            raise RuntimeError("current full GPKG SHA missing")
        current = observe_file(f["path"], full_hash)
        if any(current[k] != f[k] for k in current):
            raise RuntimeError("GPKG baseline changed: " + f["path"])
    return p


def _code_child(code, name):
    candidates = [c for c in code.co_consts if isinstance(c, types.CodeType) and c.co_name == name]
    if len(candidates) != 1:
        raise RuntimeError("reviewed constructor code missing/ambiguous")
    return candidates[0]


class ReadonlyMapsAdapter:
    def __init__(self, binding, map_root):
        self.binding, self.root = dict(binding), str(real_path(map_root))
        self.policy = validate(binding, self.root, explicit=True)
        loaded = {}
        for name, (path, _) in SOURCES.items():
            module = sys.modules.get(name)
            if module is None or real_path(module.__file__) != Path(path):
                raise RuntimeError("loaded SDK module path mismatch: " + name)
            loaded[name] = module
        self.g = loaded["nuplan.database.maps_db.gpkg_mapsdb"]
        self.creator = loaded["nuplan.database.common.blob_store.creator"]
        self.local_class = loaded["nuplan.database.common.blob_store.local_store"].LocalStore
        self.cls = self.g.GPKGMapsDB
        self.original_init = self.cls.__init__
        source = SOURCES["nuplan.database.maps_db.gpkg_mapsdb"][0]
        compiled = compile(Path(source).read_bytes(), source, "exec", dont_inherit=True)
        expected = _code_child(_code_child(compiled, "GPKGMapsDB"), "__init__")
        if self.original_init.__code__ != expected or self.original_init.__globals__ is not self.g.__dict__:
            raise RuntimeError("loaded constructor differs from reviewed source")
        if self.g.os is not os or self.g.LocalStore is not self.local_class or self.g.BlobStoreCreator is not self.creator.BlobStoreCreator:
            raise RuntimeError("GPKG module dependencies already replaced")
        self.receipt = {"schema": SCHEMA, "policy_binding": self.binding, "store": "local", "cache_from_s3": False,
            "baseline_scope": self.policy["scope"], "sources": self.policy["sources"], "ensure_calls": [],
            "source_write_permission_added": False}
        owner = self

        class OSProxy:
            def __getattr__(self, name):
                return getattr(os, name)

            def makedirs(self, name, mode=0o777, exist_ok=False):
                caller = sys._getframe(1)
                if (caller.f_code is not owner.original_init.__code__ or caller.f_globals is not owner.g.__dict__
                    or caller.f_lineno != 84 or mode != 0o777 or exist_ok is not True
                    or str(Path(name)) != str(Path(owner.root) / ".maplocks")):
                    raise RuntimeError("unreviewed directory ensure call; no syscall allowed")
                instance = caller.f_locals.get("self")
                owner.check_instance(instance)
                # Deliberately NO mkdir/makedirs call. All other operations still
                # reach the original audit guard; it has not been changed.
                owner.receipt["ensure_calls"].append({"path": str(name), "observed_unix_ns": time.time_ns(),
                    "action": "ASSERT_EXISTING_DIRECTORY_NO_SYSCALL", "actual_store_class":
                    type(instance._blob_store).__module__+"."+type(instance._blob_store).__qualname__})

        self.proxy = OSProxy()

        @functools.wraps(self.original_init)
        def initialize(instance, map_version, map_root):
            owner.check_selection()
            if map_version != VERSION or str(real_path(map_root)) != owner.root:
                raise RuntimeError("constructor map root/version mismatch")
            validate(owner.binding, owner.root, explicit=True)
            owner.original_init(instance, map_version, map_root)
            owner.check_instance(instance)

        self.wrapper = initialize
        self.check_selection()
        self.g.os, self.cls.__init__ = self.proxy, self.wrapper

    def check_selection(self):
        check_mode(explicit=True)
        if self.creator.NUPLAN_DATA_STORE != "local" or self.creator.NUPLAN_CACHE_FROM_S3 is not False:
            raise RuntimeError("loaded creator selector is not local/no-cache")

    def check_instance(self, instance):
        self.check_selection()
        if type(instance) is not self.cls or type(getattr(instance, "_blob_store", None)) is not self.local_class:
            raise RuntimeError("actual map store is not exact reviewed LocalStore")
        if (instance._map_root != self.root or instance._map_version != VERSION
            or str(real_path(instance._blob_store._root_dir)) != self.root
            or instance._metadata != json.loads(Path(self.policy["metadata"]["path"]).read_text(encoding="utf-8"))):
            raise RuntimeError("actual store/root/metadata mismatch")
        validate(self.binding, self.root, explicit=True)

    def finish(self):
        self.check_selection()
        if self.g.os is not self.proxy or self.cls.__init__ is not self.wrapper or not self.receipt["ensure_calls"]:
            raise RuntimeError("readonly map adapter missing/replaced/unused")
        validate(self.binding, self.root, explicit=True)
        self.receipt["status"] = "READONLY_MAP_BINDING_VERIFIED"
        return self.receipt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--map-root", required=True)
    parser.add_argument("--capture-current-baseline", type=Path)
    parser.add_argument("--policy", type=Path)
    parser.add_argument("--policy-sha256")
    args = parser.parse_args()
    if args.capture_current_baseline:
        dest = args.capture_current_baseline.absolute()
        root = real_path(args.map_root)
        if dest == root or root in dest.parents or not dest.parent.is_dir():
            raise RuntimeError("baseline output must be existing isolated destination outside map root")
        p = capture_baseline(root)
        with dest.open("x", encoding="utf-8") as f:
            json.dump(p, f, ensure_ascii=False, indent=2, sort_keys=True)
            f.write("\n")
        print(json.dumps({"path": str(dest), "sha256": digest(dest), "scope": p["scope"], "production_authorized": False}))
    else:
        p = validate({"path": str(args.policy), "sha256": args.policy_sha256}, args.map_root, full_hash=True)
        print(json.dumps({"status": "READONLY_PREFLIGHT_PASS", "maps": len(p["maps"]), "SDK_imported": False,
            "production_authorized": False}))


if __name__ == "__main__":
    main()
