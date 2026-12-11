"""The CL149/CL100/CL131 provider, with an explicit local model boundary."""
import csv
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import importlib
import json
import marshal
import os
from pathlib import Path
import re
import sys
import time

import numpy as np

from .common import digest, load, require, valid_sha, write_once
from .native_inputs import PROJECT, FIELDS, relative, registration_form
from .same_arm import ArmIdentity, Runtime, bind_identity, canonical, load_source

BINDING_SHA = "6f6757d20b2f36d136d01e0d51cb5865a707e2a0c29bdaeeec80cb7b7d98f5f3"
SCORE_HOME = "cl100_f3_scorer"
GATE_SOURCE = "cl149_seed2_usability_gate/cl149_gate.py"
CL131 = "cl131_post_seed2_tools/tools/cl131"


def stamp():
    return {"at_utc": datetime.now(timezone.utc).isoformat(), "monotonic_ns": time.monotonic_ns(),
            "pid": os.getpid(), "parent_pid": os.getppid()}


def native_identity(candidate):
    return ArmIdentity(**{key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")})


def source_pins(inventory, files):
    pins = {name: inventory.path_pin(files[name]) for name in
            ("truth", "checkpoint", "metadata", "window_list", "matched", "scene_manifest", "t1_book")}
    for role, names in (("cache", ["HEADER.json", "WINDOWS.jsonl"]),
                        ("ledger", ["HEADER.json", "LEDGER.jsonl"]), ("features", ["MANIFEST.json"])):
        for name in names:
            pins[role + "/" + name] = inventory.path_pin(files[role] / name)
    return pins


def make_runtime():
    binding_file = PROJECT / "records/input_bindings.json"
    require(digest(binding_file) == BINDING_SHA, "reviewed source manifest differs")
    binding = load(binding_file)["dependency_copies"]
    staged_root = PROJECT / "upstream"
    for relative_path, proof in binding.items():
        target = staged_root / relative_path
        require(target.resolve() == target and digest(target) == proof["sha256"], "staged dependency differs: " + relative_path)
    return Runtime.from_sources(staged_root), binding


def checked_module(binding, module, relative_path, functions):
    file = Path(module.__file__).resolve()
    expected = PROJECT / "upstream" / relative_path
    require(file == expected and digest(file) == binding[relative_path]["sha256"], "loaded source is not the pinned file")
    entries = {}
    for name in functions:
        code = getattr(module, name).__code__
        require(Path(code.co_filename).resolve() == file, "active callable came from another source")
        entries[name] = hashlib.sha256(marshal.dumps(code)).hexdigest()
    return {"path": str(file), "sha256": digest(file), "callables": entries}


class NativeTruth:
    """Use the original H5Truth and constrain HDF5 links before reading either field."""

    def __init__(self, provider, candidate, files, purpose, unlock, out):
        self.out, self.reads, self.closed = out, [], False
        self.provider = provider
        self.purpose = purpose
        self.native = provider.runtime.scoring.H5Truth.__new__(provider.runtime.scoring.H5Truth)
        identity = native_identity(candidate)
        key = hashlib.sha256(canonical(dict(arm=identity.arm, seed=identity.seed,
                 native_run_id=identity.native_run_id, purpose=purpose)).encode()).hexdigest()
        claim_root = provider.root / "registry" / key
        claim = load(claim_root / "claim.json")
        started = claim_root / ("f3_started.json" if purpose == "minimum_usability_gate" else "execution_started.json")
        require(claim["identity"] == asdict(identity) and claim["purpose"] == purpose
                and claim["authorization_sha256"] == unlock["registration_sha256"]
                and load(started)["state"] == "spent", "H5 access precedes the durable native purpose record")
        gate = provider.runtime.common.check_split("dev", purpose, unlock)
        require(gate["unlocked"] is True, "generated H5 did not enter the native dev parser")
        path = provider.inventory.file(files["truth"].relative_to(provider.root).as_posix(),
                                       realm="truth", content=False)
        self.raw = path.open("rb")
        try:
            if self.raw.read(8) != b"\x89HDF\r\n\x1a\n":
                raise ValueError("generated label container is not HDF5")
            self.raw.seek(0)
            h = hashlib.sha256()
            for block in iter(lambda: self.raw.read(1024 * 1024), b""):
                h.update(block)
            require(h.hexdigest() == provider.inventory.path_pin(path), "generated H5 container pin differs")
            self.raw.seek(0)
            provider.runtime.scoring.H5Truth.__init__(self.native, "dev", self.raw, str(files["cache"]), purpose, unlock)
            self.gate = self.native.gate
            require(self.gate == gate, "native H5 reader used a different scope")
            write_once(out / "truth_opened.json", dict(stamp(), stage="native_h5_opened", split=gate["split"], purpose=purpose,
                       allowed_fields=FIELDS, generated_container_sha256=h.hexdigest(),
                       claim_sha256=digest(claim_root / "claim.json"), spent_sha256=digest(started),
                       registration_sha256=unlock["registration_sha256"], h5py_version=importlib.import_module("h5py").__version__))
        except Exception:
            if getattr(self.native, "f", None) is not None:
                self.native.f.close()
            self.raw.close()
            raise

    def get(self, wid):
        import h5py
        name = self.native.group[wid]
        require(re.fullmatch(r"[A-Za-z0-9_-]+", name) is not None, "unsafe HDF5 object name")
        require(isinstance(self.native.f.get(name, getlink=True), h5py.HardLink), "H5 group link is not local")
        group = self.native.f[name]
        require(isinstance(group, h5py.Group), "H5 group is not a group")
        for field in FIELDS:
            require(isinstance(group.get(field, getlink=True), h5py.HardLink), "H5 field missing or not a local link")
            data = group[field]
            require(isinstance(data, h5py.Dataset) and not data.is_virtual and data.id.get_create_plist().get_external_count() == 0
                    and data.dtype.kind in "buif", "H5 dataset uses unbound storage or type")
        self.reads.append(wid)
        return self.native.get(wid)

    def close(self):
        if not self.closed:
            self.native.f.close()
            self.raw.close()
            self.closed = True
            write_once(self.out / "truth_closed.json", dict(stamp(), stage="native_h5_closed", purpose=self.purpose,
                       reads=len(self.reads), unique_windows=len(set(self.reads)), fields=FIELDS, opened_handles=1))


class NativeProvider:
    def __init__(self, root, inventory, implementation, forward_factory):
        self.root, self.inventory, self.implementation = root, inventory, implementation
        self.forward_factory = forward_factory
        self.runtime, self.binding = make_runtime()
        self.scorer_dir = str(self.runtime.root / SCORE_HOME)
        self.eligibility = str(Path(self.scorer_dir) / "eligibility_v1_0_1.py")
        self.cl149 = load_source("cl770_bound_cl149", self.runtime.root / GATE_SOURCE)
        self.cb, self.ledger = self.cl149.CB, self.cl149.L
        self.invariants = importlib.import_module("cl131.invariants")
        self.cs_loader = self.runtime.scoring.load_ego_scorer
        self.current_score_out = None
        self.score_loads = 0
        self.runtime.scoring.load_ego_scorer = self.load_scoring_scorer
        self.loaded = {
            "cl149": self.code(self.cl149, GATE_SOURCE, "assemble", "run_gate", "rehearse", "load_ego_scorer"),
            "cl131_scoring": self.code(self.runtime.scoring, CL131 + "/scoring.py", "score_ledger", "score_window"),
            "h5_truth": self.code_truth(),
            "cl131_common": self.code(self.runtime.common, CL131 + "/common.py", "check_split"),
            "cache": self.code(self.cb, CL131 + "/cache_build.py", "load_window", "t1_compare"),
            "ledger": self.code(self.ledger, CL131 + "/ledger.py", "run_ledger", "run_window", "load_shard"),
            "invariants": self.code(self.invariants, CL131 + "/invariants.py", "run_all"),
            "cl169_store": self.code(self.runtime.store, "cl169_seed3_posthoc_replication/cl169_store.py", "collect", "save"),
            "cl173_convert": self.code(self.runtime.converter, "cl173_label_converter/code/cl173/convert.py", "build_slice"),
        }

    def code(self, module, file, *names):
        return checked_module(self.binding, module, file, names)

    def code_truth(self):
        return {"path": self.code(self.runtime.scoring, CL131 + "/scoring.py", "score_window")["path"],
                "sha256": self.binding[CL131 + "/scoring.py"]["sha256"],
                "init_code": hashlib.sha256(marshal.dumps(self.runtime.scoring.H5Truth.__init__.__code__)).hexdigest(),
                "get_code": hashlib.sha256(marshal.dumps(self.runtime.scoring.H5Truth.get.__code__)).hexdigest()}

    def scorer_identity(self, module, elig=None):
        result = {"ego_scorer": self.code(module, SCORE_HOME + "/ego_scorer.py", "score", "aggregate", "multimodal_metrics"),
                  "references": self.code(module.RP, SCORE_HOME + "/reference_predictors.py", "references")}
        if elig is not None:
            result["eligibility"] = self.code(elig, SCORE_HOME + "/eligibility_v1_0_1.py", "ego_evaluation_eligibility")
        return result

    def load_scoring_scorer(self, directory):
        require(directory == self.scorer_dir and self.current_score_out is not None, "unexpected scorer directory or stage")
        module = self.cs_loader(directory)
        self.score_loads += 1
        write_once(self.current_score_out / f"score_scorer_load_{self.score_loads}.json",
                   dict(stamp(), loader="cl131.scoring.load_ego_scorer", modules=self.scorer_identity(module)))
        return module

    def with_score_output(self, out):
        self.current_score_out, self.score_loads = out, 0

    def check_index(self, directory, name):
        path = self.inventory.nested(directory, name)
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
        require(len({row["window_id"] for row in rows}) == len(rows), "repeated native index identity")
        return {row["window_id"]: row for row in rows}

    def input_contract(self, candidate, files):
        ledger, cache = files["ledger"], files["cache"]
        lh, ch = load(self.inventory.nested(ledger, "HEADER.json")), load(self.inventory.nested(cache, "HEADER.json"))
        bind_identity(native_identity(candidate), lh)
        require(lh["batch_size"] == 128 and lh["store"] == "full" and lh["split"] == ch["split"] == "dev"
                and lh["cache_header_sha256"] == self.runtime.common.sha256_json(ch)
                and lh["tools_sha256"] == self.runtime.common.tools_sha256()
                and ch["scene_manifest_sha256"] == self.inventory.path_pin(files["scene_manifest"])
                and ch["window_list_sha256"] == self.inventory.path_pin(files["window_list"]),
                "ledger/cache/tool or native window/manifest binding differs")
        lrows = self.check_index(ledger, "LEDGER.jsonl")
        crows = self.check_index(cache, "WINDOWS.jsonl")
        metadata = load(files["metadata"])
        require(set(lrows) == set(crows) == set(metadata) and len(crows) == candidate["expected_windows"],
                "full ledger or cache coverage differs")
        for wid, row in crows.items():
            mp = self.inventory.nested(cache, row["meta_file"])
            self.inventory.nested(cache, row["npz_file"])
            lp = self.inventory.nested(ledger, lrows[wid]["file"])
            require(lrows[wid]["cache_npz_sha256"] == row["npz_sha256"]
                    and digest(mp) == row["meta_sha256"] and digest(lp) == lrows[wid]["sha256"]
                    and metadata[wid] == load(mp) and metadata[wid]["window_id"] == wid,
                    "cache or native ledger identity changed")
        self.inventory.check_tree(files["features"])
        return crows, lrows, metadata

    def label_free(self, candidate, files):
        crows, lrows, _ = self.input_contract(candidate, files)
        adapter = self.forward_factory(candidate, files["checkpoint"])
        checked = {}
        with np.load(files["t1_book"], allow_pickle=False) as book:
            for wid, row in crows.items():
                meta, arrays = self.cb.load_window(str(files["cache"]), row)
                original = {name: book[self.runtime.common.shard_key(wid) + "_" + name]
                            for name in self.runtime.common.T1_FIELDS}
                rebuilt = {name: arrays[("s0_" if name in self.runtime.common.AGENT_FIELDS else "w_") + name]
                           for name in original}
                t1 = self.cb.t1_compare(original, rebuilt)
                require(all(t1.values()), "native T1 input mismatch")
                computed, side = self.ledger.run_window(adapter, meta, arrays, 128)
                saved, saved_side = self.ledger.load_shard(str(files["ledger"]), lrows[wid])
                require(set(computed) == set(saved) and all(np.array_equal(computed[key], saved[key]) for key in computed)
                        and dict(side, cache_npz_sha256=row["npz_sha256"]) == saved_side,
                        "native T1/T2/T4 action ledger differs")
                checked[wid] = {"t1_fields": t1, "ledger": side["checks"]}
        inv = self.invariants.run_all(adapter, str(files["cache"]), sorted(crows))
        permutation = [row for item in inv["permutation"].values() if item.get("applicable") for row in item["results"]]
        flips = [row for item in inv["batch_flip"].values() for row in item.values() if isinstance(row, dict)]
        require(inv["summary"]["T5_pass"] and
                all(row["max_xy_m"] <= 1e-3 and row["top1_same"] for row in permutation + flips),
                "registered native invariant check failed")
        return dict(candidate=candidate, epoch=100, checks={key: "pass" for key in
                    ("T1", "T2", "T3", "T4", "T5", "permutation", "batch_flip")}, raw_invariants=inv,
                    cache_and_ledger_checks=checked, forward_adapter="generated_forward_only_no_AutoBot_weights")

    def authorize(self, candidate, purpose, files):
        path = files[purpose]
        reg = load(path)
        sha = self.inventory.path_pin(path)
        require(sha == candidate["authorizations"][purpose], "candidate purpose points to another registration")
        a1 = reg.get("expected_A1_identities_sha256")
        require(purpose == "scoring" or valid_sha(a1), "A1 identities missing from joint registration")
        expected = registration_form(self.root, candidate, purpose, sources=source_pins(self.inventory, files),
                                     implementation=self.implementation, source_binding=BINDING_SHA, a1_identities=a1)
        require(reg == expected, "local registration identity, purpose or scope differs")
        return dict(purpose=purpose, registration_sha256=sha, registration_path=str(path),
                    phrase=f"DEV-UNBLIND:{purpose}:{sha}")

    def a1(self, candidate, files, out):
        unlock = self.authorize(candidate, "minimum_usability_gate", files)
        scorer, eligibility = self.cl149.load_ego_scorer(self.scorer_dir, self.eligibility)
        write_once(out / "f3_scorer_load.json", dict(stamp(), loader="CL149.load_ego_scorer",
                   modules=self.scorer_identity(scorer, eligibility)))
        windows = self.cl149.read_window_list(str(files["window_list"]), self.inventory.path_pin(files["window_list"]))
        matched = self.cl149.read_matched(str(files["matched"]), self.inventory.path_pin(files["matched"]))
        with files["matched"].open(encoding="utf-8-sig", newline="") as stream:
            matched_rows = list(csv.DictReader(stream))
        require(len(matched_rows) == len(matched), "matched list includes a duplicate recording")
        manifest_raw = load(files["scene_manifest"])["scenes"]
        manifest = self.cb.read_manifest(str(files["scene_manifest"]))
        require(len(manifest) == len(manifest_raw) and bool(matched), "duplicate scene binding or empty matched list")
        identities = set()
        metadata = load(files["metadata"])
        for row in windows:
            wid = self.cl149.wid_of(row)
            ident = self.cl149.identity(row)
            require(wid not in identities and valid_sha(ident[2]), "duplicated or invalid window-list identity")
            identities.add(wid)
            require(wid in metadata and (metadata[wid]["recording_id"], metadata[wid]["anchor_us"], metadata[wid]["vehicle_day"],
                    metadata[wid]["model_timestamps_sha256"]) == (ident[0], ident[1], row["vehicle_day"], ident[2]),
                    "window-list identity or anchor differs from admitted cache metadata")
            if ident[0] in matched:
                mapping = manifest[(ident[0], ident[1])]
                require(len(relative(mapping["path"]).parts) == 1, "scene mapping must name one admitted file")
                scene = self.inventory.nested(files["scene_root"], mapping["path"], realm="scene", content=False)
                require(self.inventory.path_pin(scene) == mapping["sha256"], "scene manifest digest differs from admitted inventory")
        require(identities == set(metadata), "window-list and cache scope differ")
        asm = self.cl149.assemble(windows, matched, manifest, str(files["scene_root"]), str(files["cache"]), str(files["ledger"]))
        rep = self.cl149.rehearse(scorer, eligibility, asm)
        require(rep["identities_sha256"] == load(files["minimum_usability_gate"])["expected_A1_identities_sha256"],
                "A1 identities differ from the joint registration")
        write_once(out / "A1.json", dict(stamp(), registration_sha256=unlock["registration_sha256"],
                   history_only_h5_unopened=True, **rep))
        return scorer, asm, unlock

    def f3(self, candidate, files, out, prepared):
        scorer, asm, unlock = prepared
        a1 = load(out / "A1.json")
        require(a1["identities_sha256"] == asm["identities_sha256"]
                and a1["registration_sha256"] == unlock["registration_sha256"], "A2 A1 identity differs")
        truth = NativeTruth(self, candidate, files, "minimum_usability_gate", unlock, out)
        try:
            result, count = self.cl149.run_gate(scorer, asm, truth)
        finally:
            truth.close()
        native = json.loads(json.dumps(self.cl149.jsonable(result), default=self.cl149._json_default))
        return dict(native, truth_windows_read=count, identities_sha256=asm["identities_sha256"],
                    native_run_gate_sha256=self.loaded["cl149"]["sha256"], A1_sha256=digest(out / "A1.json"))
