"""New-arm score/store/slice reconciliation with persistent access accounting.

The original CL169 collector and CL173 numerical converter run unchanged.
Only the converter's admitted identity is supplied in an isolated globals copy.
"""
from dataclasses import asdict, dataclass
import hashlib
import importlib
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import sys
import types

import numpy as np


SHA = re.compile(r"[0-9a-f]{64}\Z")
SOURCE_PINS = {
    "cl169_seed3_posthoc_replication/cl169_store.py": "cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959",
    "cl173_label_converter/code/cl173/convert.py": "42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233",
    "cl173_label_converter/code/cl173/common.py": "429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50",
    "cl131_post_seed2_tools/tools/cl131/scoring.py": "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",
    "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/metrics.py": "98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4",
}


class SameArmError(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise SameArmError(message)


def digest(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def load(path):
    return json.loads(Path(path).read_bytes())


def write_once(path, data):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(canonical(data) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def load_source(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@dataclass(frozen=True)
class ArmIdentity:
    arm: str
    seed: int
    native_run_id: str
    checkpoint_sha256: str

    def __post_init__(self):
        require(self.arm in {"M_X", "M_Y"}, "unknown arm identity")
        require(self.seed in {20261007, 20261008}, "unregistered fit seed")
        require(bool(re.fullmatch(r"[A-Za-z0-9_.-]+", self.native_run_id)), "invalid native run identity")
        require(SHA.fullmatch(self.checkpoint_sha256), "invalid checkpoint digest")

    @property
    def token(self):
        return f"CL417:{self.arm}:{self.seed}:{self.native_run_id}:{self.checkpoint_sha256}"


class Runtime:
    """Load exact admitted program sources without invoking their CLI entry points."""

    @classmethod
    def from_sources(cls, t5):
        obj = cls()
        obj.root = Path(t5).resolve(strict=True)
        obj.sources = {}
        for relative, expected in SOURCE_PINS.items():
            path = obj.root / relative
            require(digest(path) == expected, f"source digest mismatch: {relative}")
            obj.sources[relative] = expected
        for relative in ("cl173_label_converter/code", "cl131_post_seed2_tools/tools"):
            sys.path.insert(0, str(obj.root / relative))
        obj.converter = importlib.import_module("cl173.convert")
        obj.converter_common = importlib.import_module("cl173.common")
        obj.scoring = importlib.import_module("cl131.scoring")
        obj.ledger = importlib.import_module("cl131.ledger")
        obj.common = importlib.import_module("cl131.common")
        require(obj.common.tools_sha256() == "914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26",
                "loaded CL131 dependency package differs")
        obj.store = load_source("cl770_cl169_store", obj.root / "cl169_seed3_posthoc_replication/cl169_store.py")
        obj.metrics = load_source("cl770_baseline_metrics", obj.root / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval/metrics.py")
        for module, relative in ((obj.converter, "cl173_label_converter/code/cl173/convert.py"),
                                 (obj.converter_common, "cl173_label_converter/code/cl173/common.py"),
                                 (obj.scoring, "cl131_post_seed2_tools/tools/cl131/scoring.py")):
            require(Path(module.__file__).resolve() == (obj.root / relative).resolve(), "loaded module path mismatch")
        return obj


class AccessLedger:
    """One durable claim per native arm and purpose across separate output roots."""

    def __init__(self, registry_dir):
        self.root = Path(registry_dir).resolve()
        self.root.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def native_key(identity, purpose):
        require(purpose in {"scoring", "minimum_usability_gate"}, "unknown access purpose")
        return dict(arm=identity.arm, seed=identity.seed, native_run_id=identity.native_run_id, purpose=purpose)

    def require_unused(self, identity, purpose):
        native_key = self.native_key(identity, purpose)
        # Preserve consumption records made by the first local implementation.
        for previous in self.root.iterdir():
            require(previous.is_dir() and not previous.is_symlink(), "access registry contains an unknown record")
            try:
                recorded = load(previous / "claim.json")
                prior_identity = recorded["identity"]
                prior_key = dict(arm=prior_identity["arm"], seed=prior_identity["seed"],
                                 native_run_id=prior_identity["native_run_id"], purpose=recorded["purpose"])
            except (OSError, ValueError, KeyError) as error:
                raise SameArmError("access registry consumption is unknown") from error
            require(prior_key != native_key, "access already claimed or consumption unknown")

    def claim(self, identity, authorization_digest, purpose="scoring"):
        require(SHA.fullmatch(authorization_digest), "invalid authorization digest")
        native_key = self.native_key(identity, purpose)
        self.require_unused(identity, purpose)
        payload = dict(identity=asdict(identity), purpose=purpose, authorization_sha256=authorization_digest)
        key = hashlib.sha256(canonical(native_key).encode()).hexdigest()
        path = self.root / key
        try:
            path.mkdir()
        except FileExistsError as error:
            raise SameArmError("access already claimed or consumption unknown") from error
        write_once(path / "claim.json", dict(payload, state="claimed_consumption_unknown"))
        return AccessClaim(path, identity, purpose, authorization_digest)


@dataclass(frozen=True)
class AccessClaim:
    path: Path
    identity: ArmIdentity
    purpose: str
    authorization_digest: str

    @property
    def key(self):
        return self.path.name

    def start(self, output):
        require(self.purpose == "scoring", "wrong-purpose access claim")
        expected = dict(identity=asdict(self.identity), purpose=self.purpose,
                        authorization_sha256=self.authorization_digest, state="claimed_consumption_unknown")
        require(load(self.path / "claim.json") == expected, "claim record identity differs")
        target = Path(output).resolve()
        require(not self.path.is_relative_to(target), "access registry must be independent of output root")
        try:
            write_once(self.path / "execution_started.json", dict(output=str(target), state="spent"))
        except FileExistsError as error:
            raise SameArmError("access already started or consumption unknown") from error


def bind_identity(identity, header):
    model = header.get("model", {})
    observed = (header.get("arm"), header.get("seed"), model.get("run_id"), model.get("checkpoint_sha256"),
                model.get("epoch_completed"))
    expected = (identity.arm, identity.seed, identity.native_run_id, identity.checkpoint_sha256, 100)
    require(observed == expected, "ledger belongs to a different native arm")


class BufferedTruth:
    """Keep the first score read in memory for the store's second numerical pass."""

    def __init__(self, original):
        self.original = original
        self.gate = original.gate
        self.table = {}
        self.read_closed = False

    def get(self, wid):
        if wid not in self.table:
            require(not self.read_closed, "store requested a window outside persisted scoring support")
            gt, mask = self.original.get(wid)
            self.table[wid] = (np.array(gt, copy=True), np.array(mask, copy=True))
        return self.table[wid]


def score_and_store(runtime, identity, claim, ledger, cache, scorer_dir, truth_factory, out,
                    *, synthetic_scorer=None, synthetic_scorer_identity=None):
    """Save original scoring outputs, then a CL169 store, through one truth factory."""
    ledger, cache, out = Path(ledger), Path(cache), Path(out)
    header = load(ledger / "HEADER.json")
    bind_identity(identity, header)
    require(claim.identity == identity, "access claim belongs to another arm")
    require(not out.exists(), "score destination already exists")
    require(header["split"] in {"synthetic", "dev"}, "unexpected scoring split")
    if synthetic_scorer is not None:
        require(header["split"] == "synthetic" and SHA.fullmatch(synthetic_scorer_identity or ""),
                "synthetic scorer requires a synthetic ledger and provider identity")
        scorer_binding = dict(mode="synthetic_provider", sha256=synthetic_scorer_identity)
        scorer = synthetic_scorer
    else:
        scorer = runtime.scoring.load_ego_scorer(str(scorer_dir))
        scorer_binding = dict(mode="original_cl100", ego_scorer_sha256=digest(Path(scorer_dir) / "ego_scorer.py"),
                              reference_predictors_sha256=digest(Path(scorer_dir) / "reference_predictors.py"))
    claim.start(out)
    out.mkdir()
    source = truth_factory()
    require(source.gate["split"] == header["split"] and source.gate["purpose"] == "scoring", "truth gate differs")
    if header["split"] == "dev":
        require(source.gate.get("unlocked") is True and
                source.gate.get("registration_sha256") == claim.authorization_digest, "truth authorization differs")
    buffered = BufferedTruth(source)
    scoring_fn = runtime.scoring.score_ledger
    if synthetic_scorer is not None:
        namespace = dict(scoring_fn.__globals__, load_ego_scorer=lambda _: scorer)
        scoring_fn = types.FunctionType(scoring_fn.__code__, namespace, scoring_fn.__name__, scoring_fn.__defaults__)
    try:
        summary = scoring_fn(str(ledger), str(cache), buffered, str(scorer_dir), str(out / "score"))
        score_files = {name: digest(out / "score" / name) for name in ("actions.csv", "windows.csv", "SUMMARY.json")}
        write_once(out / "score.persisted.json", dict(identity=asdict(identity), sha256=score_files,
                   ledger_header_sha256=digest(ledger / "HEADER.json"), access_key=claim.key,
                   implementation_sha256=SOURCE_PINS["cl131_post_seed2_tools/tools/cl131/scoring.py"],
                   scorer_binding=scorer_binding))
        buffered.read_closed = True
        data = runtime.store.collect(scorer, str(ledger), buffered, runtime.ledger, runtime.common.SCORE_FRAMES, log=None)
        store_path = out / "store.npz"
        require(not store_path.exists(), "store destination already exists")
        store_header = runtime.store.save(str(store_path), data, dict(identity=asdict(identity),
            arm=identity.arm, seed=identity.seed, native_run_id=identity.native_run_id,
            checkpoint_sha256=identity.checkpoint_sha256, split=header["split"], purpose="scoring",
            ledger_header_sha256=digest(ledger / "HEADER.json"), cache_header_sha256=digest(cache / "HEADER.json"),
            access_key=claim.key, truth_gate=buffered.gate, numpy_version=np.__version__,
            store_script_sha256=SOURCE_PINS["cl169_seed3_posthoc_replication/cl169_store.py"],
            scorer_binding=scorer_binding))
        receipt = dict(identity=asdict(identity), access_key=claim.key, score_sha256=score_files,
                       store_sha256=digest(store_path), windows=store_header["n_windows"], actions=store_header["n_actions"],
                       label_window_reads=len(buffered.table), status="score_store_persisted", scorer_binding=scorer_binding)
        write_once(out / "store.persisted.json", receipt)
        write_once(claim.path / "score_store_completed.json", receipt)
        return receipt
    finally:
        close = getattr(source, "close", None)
        if close is not None:
            close()
        elif getattr(source, "f", None) is not None:
            source.f.close()


def checked_features(runtime, features):
    features = Path(features)
    manifest = load(features / "MANIFEST.json")
    binding = runtime.converter_common.feature_binding(str(features))
    for name, want in binding.items():
        require(SHA.fullmatch(want) and digest(features / name) == want, f"feature binding differs: {name}")
    require(set(binding) == set(runtime.converter_common.BINDING_FILES), "feature binding inventory differs")
    return binding


def build_new_arm_slice(runtime, identity, score_dir, cache, features, out):
    """Parameterize identity in a private function globals mapping, preserving its code."""
    score_dir, cache, features, out = map(Path, (score_dir, cache, features, out))
    score = load(score_dir / "score.persisted.json")
    store = load(score_dir / "store.persisted.json")
    require(score["identity"] == store["identity"] == asdict(identity), "persisted score or store identity differs")
    require(score["access_key"] == store["access_key"], "score/store authorization differs")
    for name, want in score["sha256"].items():
        require(digest(score_dir / "score" / name) == want, f"persisted score changed: {name}")
    require(store["score_sha256"] == score["sha256"] and digest(score_dir / "store.npz") == store["store_sha256"],
            "persisted store changed")
    store_header, _, _ = runtime.converter.load_store(str(score_dir / "store.npz"))
    require(store_header.get("cache_header_sha256") == digest(cache / "HEADER.json") and
            store_header.get("ledger_header_sha256") == score["ledger_header_sha256"] and
            store_header.get("access_key") == score["access_key"] and
            store_header.get("scorer_binding") == store["scorer_binding"] == score["scorer_binding"],
            "persisted source binding changed")
    binding = checked_features(runtime, features)
    original = runtime.converter.build_slice
    systems_before = runtime.converter.SYSTEMS
    namespace = dict(original.__globals__, SYSTEMS=(identity.token,))
    adapted = types.FunctionType(original.__code__, namespace, original.__name__, original.__defaults__)
    arrays, info = adapted(identity.token, str(score_dir / "score/actions.csv"), str(score_dir / "score/windows.csv"),
                           str(score_dir / "store.npz"), str(cache), str(features))
    require(runtime.converter.SYSTEMS is systems_before and systems_before == (20261006, 20261007, 20261008),
            "original converter systems changed")
    require(info["store_header"]["identity"] == asdict(identity), "converted store belongs to another arm")
    out.mkdir()
    sources = dict(actions_csv=score["sha256"]["actions.csv"], windows_csv=score["sha256"]["windows.csv"],
                   store=store["store_sha256"], cache_header=digest(cache / "HEADER.json"),
                   ledger_header=score["ledger_header_sha256"])
    header = dict(format="cl417-native-arm-slice-v1", identity=asdict(identity), system=identity.token,
                  binding=binding, sources=sources, units="mm", metrics=list(runtime.converter.METRICS), arrays={},
                  windows=info["n_windows"], actions=info["n_actions"],
                  numerical_converter_sha256=SOURCE_PINS["cl173_label_converter/code/cl173/convert.py"],
                  identity_adapter_sha256=digest(__file__), numerical_bytecode_unchanged=adapted.__code__ is original.__code__)
    for name in runtime.converter.ARRAYS:
        path = out / (name + ".npy")
        with path.open("xb") as stream:
            np.save(stream, arrays[name], allow_pickle=False)
        header["arrays"][name] = dict(sha256=digest(path), shape=list(arrays[name].shape), dtype=str(arrays[name].dtype))
    write_once(out / "HEADER.json", header)
    return header


def slice_reference(runtime, slice_dir, features, metadata, identity=None):
    """Read the original CL173 top1 slice with its registered window/slot order."""
    slice_dir, features = Path(slice_dir), Path(features)
    header = load(slice_dir / "HEADER.json")
    if identity is not None:
        require(header.get("format") == "cl417-native-arm-slice-v1" and header["identity"] == asdict(identity),
                "new-arm slice identity differs")
    binding = checked_features(runtime, features)
    require(header["binding"] == binding, "slice has another feature order")
    arrays = {}
    for name in ("D", "Gdel", "JS0", "switch"):
        path = slice_dir / (name + ".npy")
        declared = header["arrays"][name]
        require(digest(path) == declared["sha256"], f"slice array digest differs: {name}")
        arrays[name] = np.load(path, allow_pickle=False)
        require(list(arrays[name].shape) == declared["shape"] and str(arrays[name].dtype) == declared["dtype"],
                f"slice array shape or dtype differs: {name}")
    ev, wi, idx = runtime.converter.load_features(str(features))
    ids = [row["window_id"] for row in ev]
    require(set(ids) == set(metadata), "slice and metadata keys differ")
    require(arrays["JS0"].shape == (3, len(ev)) and arrays["Gdel"].shape == (3, 14 * len(wi)) and
            arrays["D"].shape == (3, len(idx)), "slice array support differs")
    reference, eligible = {}, {}
    for position, row in enumerate(ev):
        wid = row["window_id"]
        count = int(metadata[wid]["N_w"])
        widx, candidates = int(row["widx"]), int(row["L_w"])
        require(candidates == max(count - 14, 0), "slice candidate support differs")
        eligible[wid] = count > 14
        h = hdel = 0.0
        if eligible[wid]:
            require(0 <= widx < len(wi), "replaceable window has no feature row")
            feature = wi[widx]
            require(feature["window_id"] == wid and int(feature["L_w"]) == candidates and
                    int(feature["n_rows"]) == 14 * candidates, "slice feature row mismatch")
            start, length = int(feature["row_offset"]), int(feature["n_rows"])
            h = float(max(0.0, arrays["D"][0, start:start + length].max()))
            hdel = float(max(0.0, arrays["Gdel"][0, 14 * widx:14 * (widx + 1)].max()))
        else:
            require(widx == -1, "structural-zero window has a replacement row")
        reference[wid] = dict(J=float(arrays["JS0"][0, position]), H=h, Hdel=hdel)
    return reference, eligible


def compare_strict(runtime, observed, reference, eligible):
    require(set(observed) == set(reference) == set(eligible), "reference keys differ")
    report = runtime.metrics.compare_reference(observed, reference, eligible)
    for metric in ("J", "H", "Hdel"):
        statistic = report[metric]
        require(statistic["equal_count"] == len(observed) and math.isfinite(statistic["max_abs_diff_mm"]) and
                statistic["max_abs_diff_mm"] <= runtime.metrics.TOL, f"{metric} reference comparison exceeded tolerance")
    return report


def verify_historical_reference(runtime, windows, actions, metadata, features, slice_dir):
    """B3 operates only on stored historical outputs, before a new truth factory."""
    header = load(Path(slice_dir) / "HEADER.json")
    require(header.get("format") == runtime.converter_common.SLICE_FORMAT and
            header.get("system") in runtime.converter_common.SYSTEMS, "historical slice identity differs")
    observed = runtime.metrics.same_arm_extract(Path(windows), Path(actions), metadata)
    reference, eligible = slice_reference(runtime, slice_dir, features, metadata)
    report = compare_strict(runtime, observed, reference, eligible)
    return dict(stage="historical_reference", status="pass", windows=len(observed), statistics=report,
                reference_sha256=digest(Path(slice_dir) / "HEADER.json"),
                sources=dict(windows=digest(windows), actions=digest(actions), slice_header=digest(Path(slice_dir) / "HEADER.json")))


def convert_and_reconcile(runtime, identity, score_dir, cache, features, metadata, out):
    """Offline conversion consumes persisted score and store, without a truth source."""
    score_dir, out = Path(score_dir), Path(out)
    header = build_new_arm_slice(runtime, identity, score_dir, cache, features, out)
    observed = runtime.metrics.same_arm_extract(score_dir / "score/windows.csv", score_dir / "score/actions.csv", metadata)
    reference, eligible = slice_reference(runtime, out, features, metadata, identity)
    report = compare_strict(runtime, observed, reference, eligible)
    write_once(out / "window_metrics.json", observed)
    receipt = dict(arm=identity.arm, seed=identity.seed, native_run_id=identity.native_run_id,
                   checkpoint_sha256=identity.checkpoint_sha256, purpose="scoring", stage="reconcile", status="pass",
                   windows=len(observed), statistics=report, comparison=report, structural_zeros_checked=True,
                   keys_and_order_checked=True, access_key=load(score_dir / "store.persisted.json")["access_key"],
                   reference_sha256=digest(out / "HEADER.json"), per_window_sha256=digest(out / "window_metrics.json"),
                   implementation_sha256=digest(__file__), slice=dict(header_sha256=digest(out / "HEADER.json"),
                   binding=header["binding"], sources=header["sources"]),
                   score=load(score_dir / "score.persisted.json"), store=load(score_dir / "store.persisted.json"))
    write_once(out / "reconciliation.json", receipt)
    return receipt
