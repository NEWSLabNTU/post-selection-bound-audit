"""Exact reviewed constructor AST; synthetic files/dependencies, NO SDK import.

All negative mutations are within newly created test directories. Test-only
SOURCES/METADATA_SHA substitutions are not a production configuration option.
"""
import argparse
import ast
import io
import json
import os
import shutil
import subprocess
import sys
import types
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "code"))
import readonly_maps as rm
from runtime_contract import RuntimeGuard


def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True)+"\n", encoding="utf-8")


def source_files(evidence):
    d44 = evidence/"task_D_v0_44_maplock_readonly_classification"/"source"
    d45 = evidence/"task_D_v0_45_map_store_readonly_chain"/"source"
    return {
        "nuplan.database.maps_db.gpkg_mapsdb": d44/"gpkg_mapsdb.py",
        "nuplan.database.common.blob_store.creator": d45/"database/common/blob_store/creator.py",
        "nuplan.database.common.blob_store.local_store": d45/"database/common/blob_store/local_store.py",
        "nuplan.database.common.blob_store.blob_store": d45/"database/common/blob_store/blob_store.py",
        "nuplan.common.maps.nuplan_map.nuplan_map": d45/"common/maps/nuplan_map/nuplan_map.py",
        "nuplan.common.maps.nuplan_map.map_factory": d44/"map_factory.py",
        "scenarionet.converter.nuplan.utils": d45/"scenarionet/utils.py",
        "scenarionet.converter.nuplan.block_utils.route_utils": d45/"scenarionet/block_utils/route_utils.py",
    }


def setup(root, evidence):
    root.mkdir(parents=True, exist_ok=False)
    files = source_files(evidence)
    # Verify real evidence first, then copy sources into owned fixture paths.
    sources = {}
    for n, (name, path) in enumerate(files.items()):
        assert rm.digest(path) == rm.SOURCES[name][1]
        target = root/("source-"+str(n)+".py")
        shutil.copyfile(path, target)
        sources[name] = (str(target), rm.digest(target))
    rm.SOURCES = sources  # TEST ONLY, never a runtime policy field
    maps = root/"maps"; maps.mkdir(); (maps/".maplocks").mkdir()
    meta = {name: {"version": "test-v1", "layers": {}} for name in sorted(rm.LOCATIONS)}
    write(maps/(rm.VERSION+".json"), meta)
    rm.METADATA_SHA = rm.digest(maps/(rm.VERSION+".json"))  # TEST ONLY
    for name in sorted(rm.LOCATIONS):
        p = maps/name/"test-v1"; p.mkdir(parents=True)
        (p/"map.gpkg").write_bytes(("NOT_A_REAL_GPKG:"+name).encode())
    os.environ["NUPLAN_DATA_STORE"] = "local"
    os.environ["NUPLAN_CACHE_FROM_S3"] = "false"
    policy = rm.capture_baseline(maps)
    config = root/"policy.json"; write(config, policy)
    return maps, {"path": str(config), "sha256": rm.digest(config)}, policy


def fixture_modules():
    modules = {}
    for name, (path, _) in rm.SOURCES.items():
        m = types.ModuleType(name); m.__file__ = path
        sys.modules[name] = m; modules[name] = m
    local = modules["nuplan.database.common.blob_store.local_store"]
    local.__dict__.update(io=io, os=os, Path=Path, BlobStore=object,
        BinaryIO=object, Tuple=__import__("typing").Tuple, Type=__import__("typing").Type,
        BlobStoreKeyNotFound=FileNotFoundError)
    # Execute actual LocalStore class code only (imports, including cloud, omitted).
    tree = ast.parse(Path(local.__file__).read_text())
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "LocalStore")
    future = [n for n in tree.body if isinstance(n, ast.ImportFrom) and n.module == "__future__"]
    exec(compile(ast.Module(body=future+[cls], type_ignores=[]), local.__file__, "exec", dont_inherit=True), local.__dict__)
    creator = modules["nuplan.database.common.blob_store.creator"]
    creator.NUPLAN_DATA_STORE, creator.NUPLAN_CACHE_FROM_S3 = "local", False
    creator.factory_calls = []
    class Factory:
        @staticmethod
        def create_mapsdb(map_root):
            creator.factory_calls.append(map_root)
            return local.LocalStore(map_root)
    creator.BlobStoreCreator = Factory
    g = modules["nuplan.database.maps_db.gpkg_mapsdb"]
    g.__dict__.update(os=os, json=json, LocalStore=local.LocalStore, BlobStoreCreator=Factory,
        MAP_DIMENSIONS={}, MAX_ATTEMPTS=360, SECONDS_BETWEEN_ATTEMPTS=5)
    tree = ast.parse(Path(g.__file__).read_text())
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "GPKGMapsDB")
    ctor = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__")
    cls.bases = []; cls.body = [ctor]
    exec(compile(ast.Module(body=[cls], type_ignores=[]), g.__file__, "exec", dont_inherit=True), g.__dict__)
    g.load_calls = []
    g.GPKGMapsDB._load_map_data = lambda self: g.load_calls.append("SYNTHETIC_VECTOR_READER")
    return g, creator, local


def snapshot(root):
    return {str(p.relative_to(root)): (rm.identity(p.lstat()), rm.digest(p) if p.is_file() else None)
        for p in [root, *sorted(root.rglob("*"))]}


def run(case, root, evidence):
    maps, binding, policy = setup(root, evidence)
    g, creator, local = fixture_modules()
    no_calls = []
    def forbidden(*args, **kwargs):
        no_calls.append((str(args), str(kwargs)))
        raise AssertionError("unexpected mkdir/makedirs syscall")
    if case == "missing_dir":
        (maps/".maplocks").rmdir()  # owned empty fixture directory ONLY
    elif case in ("missing_map", "pre_reserve_missing_map"):
        Path(policy["maps"][0]["path"]).unlink()  # tiny owned fake GPKG ONLY
    elif case == "wrong_mode":
        os.environ["NUPLAN_DATA_STORE"] = "s3"
    elif case == "wrong_creator_mode":
        creator.NUPLAN_DATA_STORE = "http"
    elif case == "cache_mode":
        creator.NUPLAN_CACHE_FROM_S3 = True
    elif case == "changed_source":
        p = Path(rm.SOURCES["nuplan.database.maps_db.gpkg_mapsdb"][0]); p.write_bytes(p.read_bytes()+b"\n# fixture mutation\n")
    elif case == "changed_metadata":
        p = maps/(rm.VERSION+".json"); p.write_bytes(p.read_bytes()+b" ")
    elif case == "changed_map_identity":
        Path(policy["maps"][0]["path"]).write_bytes(b"changed owned fake GPKG")
    elif case == "wrong_policy_hash":
        binding["sha256"] = "0"*64
    elif case == "wrong_actual_store":
        class UnexpectedStore(local.LocalStore):
            pass
        creator.BlobStoreCreator.create_mapsdb = staticmethod(lambda map_root: UnexpectedStore(map_root))
    elif case == "changed_loaded_constructor":
        g.GPKGMapsDB.__init__ = lambda self, *args: None
    if case == "pre_reserve_missing_map":
        import recording_dispatcher as dispatcher
        plan = root/"plan.json"; write(plan, {})
        spec = root/"spec.json"; write(spec, {"schema":"task-c-recording-dispatch-v1", "batch_id":"test-only",
            "plan_sha256":rm.digest(plan), "split":"dev", "execution":{"workers":1,"internal_threads":1,"gpu":False},
            "lifecycle":"separate-runtime-preexit-held-postexit-close-v1", "mode":"ISOLATION",
            "readonly_maps":binding, "map_root":str(maps)})
        with patch.object(dispatcher, "require_linux", lambda:None), patch.object(dispatcher, "LedgerClient") as client:
            try:
                dispatcher.RecordingDispatcher().dispatch(batch_id="test-only",plan_path=plan,plan_sha256=rm.digest(plan),
                    dispatch_spec_path=spec,dispatch_spec_sha256=rm.digest(spec),config_path=root/"absent-config.json",
                    endpoint={},output_root=root/"absent-output",admission={})
            except FileNotFoundError:
                pass
            else:
                raise AssertionError("missing map reached dispatch")
            client.assert_not_called()
        return {"case":case,"status":"PASS","RPC_clients_created":0,"reserves":0,"HELD_created":0,
            "SDK_imported":False,"fixture_scope":"OWNED_TINY_FAKE_MAPS_ONLY"}
    before = snapshot(maps)
    adapter, error = None, None
    with patch.object(os, "makedirs", forbidden), patch.object(os, "mkdir", forbidden):
        try:
            rm.validate(binding, maps, full_hash=True, explicit=True)
            adapter = rm.ReadonlyMapsAdapter(binding, maps)
            if case == "unknown_callsite":
                g.os.makedirs(maps/".maplocks", exist_ok=True)
            else:
                instance = g.GPKGMapsDB(rm.VERSION, str(maps))
                result = adapter.finish()
                assert type(instance._blob_store) is local.LocalStore
                assert result["ensure_calls"][0]["action"] == "ASSERT_EXISTING_DIRECTORY_NO_SYSCALL"
        except (RuntimeError, FileNotFoundError) as exc:
            error = str(exc)
    if case in ("existing", "source_write_still_denied"):
        assert error is None, error
        assert len(adapter.receipt["ensure_calls"]) == 1 and len(g.load_calls) == 1
    else:
        assert error, "negative fixture accepted: "+case
        assert not g.load_calls
    assert no_calls == []
    assert snapshot(maps) == before, "source fixture changed during adapter call"
    if case == "source_write_still_denied":
        class Client:
            def authorize_write(self, **kwargs):
                raise AssertionError("source write must not request runtime allowance")
        guard = RuntimeGuard(Client(), {"token":"fake", "reserved_bytes":1<<20}, root/"runtime", root/"publish")
        for event, args in (("os.mkdir", (str(maps/"new"), 0o777, -1)),
            ("open", (str(maps/".maplocks"/"new.lock"), "w", os.O_WRONLY|os.O_CREAT|os.O_TRUNC)),
            ("os.remove", (str(maps/"existing"), -1))):
            try: guard.audit(event, args)
            except RuntimeError as exc: assert "outside reserved roots" in str(exc)
            else: raise AssertionError("source mutation accepted")
        sys.addaudithook(guard.audit)
        for action in (lambda: (maps/"new").mkdir(), lambda: open(maps/".maplocks"/"new.lock", "w"),
                       lambda: Path(policy["maps"][0]["path"]).unlink()):
            try: action()
            except RuntimeError as exc: assert "outside reserved roots" in str(exc)
            else: raise AssertionError("real source mutation syscall accepted")
        assert snapshot(maps) == before
    return {"case":case, "status":"PASS", "error":error, "mkdir_calls":0, "lock_operations":0,
        "source_snapshot_unchanged":True, "SDK_imported":False, "exact_D44_constructor_AST":True,
        "dependency_and_GPKG_data":"SYNTHETIC", "production_authorized":False}


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--case"); parser.add_argument("--root", required=True)
    parser.add_argument("--evidence-root", required=True); args = parser.parse_args()
    root, evidence = Path(args.root).resolve(), Path(args.evidence_root).resolve()
    if args.case:
        print(json.dumps(run(args.case, root, evidence), sort_keys=True)); return
    root.mkdir(parents=True, exist_ok=False)
    cases = []
    for case in ("existing", "missing_dir", "missing_map", "wrong_mode", "wrong_creator_mode", "cache_mode",
        "wrong_actual_store", "changed_source", "changed_metadata", "changed_map_identity", "wrong_policy_hash",
        "unknown_callsite", "changed_loaded_constructor", "pre_reserve_missing_map", "source_write_still_denied"):
        p = subprocess.run([sys.executable, "-B", __file__, "--case",case,"--root",str(root/case),
            "--evidence-root",str(evidence)], capture_output=True, text=True, timeout=30)
        assert p.returncode == 0, (case,p.stdout,p.stderr)
        result = json.loads(p.stdout); write(root/(case+".json"), result); cases.append(result)
    result = {"status":"PASS", "cases":cases, "server_connected":False, "real_SDK_acceptance":"D_REQUIRED_NOT_RUN"}
    write(root/"RESULT.json", result); print(json.dumps(result))


if __name__ == "__main__":
    main()
