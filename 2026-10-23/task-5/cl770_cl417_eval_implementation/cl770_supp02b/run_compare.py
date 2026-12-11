"""Run both original readers and compare their synthetic Top-1 quantities."""

import importlib.util
import json
import math
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import numpy as np

# Isolated Python does not put this script's directory on sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from make_fixture import (ACTIONS, BAD_DELETION, CACHE, D_SHIFT, FEATURES, FIXTURE, K, SHIFT_MM,
                          STORE, SYSTEM, TARGET, WINDOWS, generate, read_csv, write_json)
from verify_bindings import CL173, COMMON, CONVERT, METRICS, ROOT, TAIPEI, check_inputs, pinned, require, sha


RECORDS = ROOT / "records" / "comparison_01"
PLAN = ROOT / "ACCEPTANCE_PLAN.md"
CASE_ACTIONS = {"positive": ACTIONS, "d_shift": D_SHIFT, "bad_deletion": BAD_DELETION}
QUANTITIES = ("J", "H", "Hdel")
MARKER = "CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER"
TOL = 1e-9


def now():
    return datetime.now(TAIPEI).isoformat(timespec="milliseconds")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def metrics_module():
    pinned(METRICS)
    spec = importlib.util.spec_from_file_location("bound_metrics", METRICS)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.TOL == TOL and module.K == K, "bound metrics constants")
    return module


def input_path(case, expected_sha):
    path = CASE_ACTIONS[case]
    require(path.resolve(strict=True) == path and sha(path) == expected_sha, "action table binding")
    print(f"OPEN actions={path} sha256={expected_sha}", flush=True)
    return path


def metrics_child(case, expected_sha):
    path = input_path(case, expected_sha)
    entries = (CACHE / "WINDOWS.jsonl").read_text(encoding="utf-8").splitlines()
    metadata = {}
    for line in entries:
        row = json.loads(line)
        wid = row["window_id"]
        meta = CACHE / "meta" / f"{wid}.json"
        require(meta.resolve(strict=True).parent == CACHE / "meta" and
                row["meta_file"] == meta.relative_to(CACHE).as_posix() and sha(meta) == row["meta_sha256"],
                f"synthetic metadata binding for {wid}")
        metadata[wid] = load_json(meta)
    print(f"OPEN windows={WINDOWS} sha256={sha(WINDOWS)}", flush=True)
    values = metrics_module().same_arm_extract(WINDOWS, path, metadata)
    write_json(RECORDS / f"metrics_{case}.json", values)
    print(f"METRICS_COMPLETE windows={len(values)}")


def convert_child(case, expected_sha):
    path = input_path(case, expected_sha)
    for file in (CONVERT, COMMON, CL173 / "__init__.py"):
        pinned(file)
    sys.path.insert(0, str(CL173.parent))
    from cl173 import common, convert

    require(Path(convert.__file__).resolve() == CONVERT and Path(common.__file__).resolve() == COMMON,
            "original CL173 import binding")
    cache_header = CACHE / "HEADER.json"
    require(load_json(cache_header)["split"] == "synthetic", "cache split binding")
    with np.load(STORE, allow_pickle=False) as store:
        require(json.loads(bytes(store["header_json"]))["split"] == "synthetic", "store split binding")
    return convert.main(["--system", str(SYSTEM), "--kind", "synthetic", "--actions", str(path),
                         "--windows", str(WINDOWS), "--store", str(STORE), "--cache", str(CACHE),
                         "--features", str(FEATURES), "--out", str(RECORDS / f"slice_{case}"),
                         "--expect-actions", expected_sha, "--expect-windows", sha(WINDOWS),
                         "--expect-store", sha(STORE), "--expect-cache", sha(cache_header)])


def capture(name, stage, case, sources):
    argv = [sys.executable, "-I", "-X", "utf8", "-B", __file__, stage, case, sources[CASE_ACTIONS[case]]]
    started = now()
    result = subprocess.run(argv, capture_output=True, cwd=ROOT, check=False)
    with (RECORDS / f"{name}.stdout.txt").open("xb") as stream:
        stream.write(result.stdout)
    with (RECORDS / f"{name}.stderr.txt").open("xb") as stream:
        stream.write(result.stderr)
    write_json(RECORDS / f"{name}.meta.json",
               dict(argv=argv, cwd=str(ROOT), rc=result.returncode, started_taipei=started, ended_taipei=now()))
    print(f"PROCESS {name} rc={result.returncode}", flush=True)
    return result


def read_slice(sources):
    directory = RECORDS / "slice_positive"
    header = load_json(directory / "HEADER.json")
    require(header["kind"] == "synthetic" and header["marker"] == MARKER and header["system"] == SYSTEM and
            header["converter_sha256"] == pinned(CONVERT) and header["sources"]["store_header"]["split"] == "synthetic",
            "converter slice identity")
    for key, path in (("actions_csv", ACTIONS), ("windows_csv", WINDOWS), ("store", STORE),
                      ("cache_header", CACHE / "HEADER.json")):
        require(header["sources"][key]["sha256"] == sources[path] and
                Path(header["sources"][key]["path"]) == path, f"converter slice input: {key}")
    for name, digest in header["binding"].items():
        require(sources[FEATURES / name] == digest, f"converter feature binding: {name}")
    require(set(header["arrays"]) == {"D", "Gdel", "JS0", "switch"}, "converter array names")
    arrays = {}
    for name, info in header["arrays"].items():
        path = directory / f"{name}.npy"
        require(sha(path) == info["sha256"], f"converter array binding: {name}")
        arrays[name] = np.load(path, allow_pickle=False)
        require(list(arrays[name].shape) == info["shape"] and str(arrays[name].dtype) == info["dtype"],
                f"converter array type: {name}")
    require(header["metrics"] == ["top1", "pw", "min6"], "converter Top-1 row identity")
    return header, arrays


def derive_reference(arrays, windows, features):
    reference = {}
    for i, window in enumerate(windows):
        wid, widx = window["window_id"], int(window["widx"])
        j = float(arrays["JS0"][0, i])
        h = hdel = 0.0
        if widx >= 0:
            row = features[widx]
            start, size = int(row["row_offset"]), int(row["n_rows"])
            require(row["window_id"] == wid and size == K * int(window["L_w"]), f"reference support: {wid}")
            h = max(0.0, float(arrays["D"][0, start:start + size].max()))
            hdel = max(0.0, float(arrays["Gdel"][0, K * widx:K * (widx + 1)].max()))
        reference[wid] = dict(J=j, H=h, Hdel=hdel)
    return reference


def check_report(report, n):
    require(set(report) == set(QUANTITIES), "comparison result quantities")
    for name, stat in report.items():
        require(set(stat) == {"equal_count", "max_abs_diff_mm"}, f"comparison result fields: {name}")
        count, delta = stat["equal_count"], stat["max_abs_diff_mm"]
        require(type(count) is int and 0 <= count <= n and type(delta) is float and
                math.isfinite(delta) and delta >= 0.0, f"comparison result types or ranges: {name}")
        require((count == n) == (delta <= TOL), f"comparison result count/max consistency: {name}")


def numeric_control(arrays, feature_windows, windows, actual, reference, eligible):
    feature = next(row for row in feature_windows if row["window_id"] == TARGET)
    row = int(feature["row_offset"])
    key = np.load(FEATURES / "index_oi.npy", allow_pickle=False)[row, :3]
    require(tuple(key) == (int(feature["widx"]), 1, 0) and arrays["D"][0, row] == 1.25,
            "one-slot numeric control action binding")
    edited = arrays["D"].copy()
    old = float(edited[0, row])
    edited[0, row] = old + float(SHIFT_MM)
    changes = np.argwhere(edited != arrays["D"])
    require(changes.tolist() == [[0, row]], "one-cell numeric control difference")
    changed_ref = derive_reference(dict(arrays, D=edited), windows, feature_windows)
    diff = [wid for wid in reference if reference[wid] != changed_ref[wid]]
    require(diff == [TARGET], "one-window numeric control difference")
    report = metrics_module().compare_reference(actual, changed_ref, eligible)
    check_report(report, len(actual))
    require(report["H"]["equal_count"] == len(actual) - 1 and report["H"]["max_abs_diff_mm"] > TOL and
            report["J"]["equal_count"] == report["Hdel"]["equal_count"] == len(actual),
            "comparison missed numeric control")
    return dict(window=TARGET, slot=1, candidate_index=0, array_row=row, before_mm=old, after_mm=float(edited[0, row]),
                requested_delta_mm=str(SHIFT_MM), only_window_changed=diff, quantities=report)


def main():
    frozen = load_json(ROOT / "records" / "00_pre_run.json")
    frozen_files = ("ACCEPTANCE_PLAN.md", "verify_bindings.py", "make_fixture.py", "run_compare.py")
    require(set(frozen["sha256"]) == set(frozen_files), "frozen file set")
    for name in frozen_files:
        require(sha(ROOT / name) == frozen["sha256"][name], f"frozen artifact changed: {name}")
    print(f"START_TAIPEI {now()} PLAN_SHA256 {sha(PLAN)} ENV python={sys.version.split()[0]} numpy={np.__version__}",
          flush=True)
    check_inputs()
    RECORDS.mkdir()
    generate()
    # Enumerate only the fixture directory this run just created.
    sources = {path: sha(path) for path in sorted(FIXTURE.rglob("*")) if path.is_file()}
    write_json(RECORDS / "fixture_pins.json", {p.relative_to(ROOT).as_posix(): value for p, value in sources.items()})

    m = capture("01_metrics_positive", "metrics", "positive", sources)
    c = capture("02_convert_positive", "convert", "positive", sources)
    require(m.returncode == c.returncode == 0, "positive intake failed. Inspect both raw process receipts")
    actual = load_json(RECORDS / "metrics_positive.json")
    header, arrays = read_slice(sources)
    window_rows = read_csv(WINDOWS)
    eval_windows = read_csv(FEATURES / "eval_windows.csv")
    feature_windows = read_csv(FEATURES / "windows_index.csv")
    eligible = {row["window_id"]: int(row["N_w"]) > K for row in window_rows}
    require(list(actual) == list(eligible) == [w["window_id"] for w in eval_windows] and
            header["counts"] == {"windows": len(eligible), "actions": len(read_csv(ACTIONS))} and
            all((int(w["widx"]) >= 0) == eligible[w["window_id"]] for w in eval_windows),
            "complete positive coverage and structural indexing")
    reference = derive_reference(arrays, eval_windows, feature_windows)
    report = metrics_module().compare_reference(actual, reference, eligible)
    n = len(eligible)
    check_report(report, n)
    per_window = {wid: {q: dict(metrics_mm=actual[wid][q], convert_mm=reference[wid][q],
                                 abs_diff_mm=abs(actual[wid][q] - reference[wid][q])) for q in QUANTITIES}
                  for wid in eligible}
    write_json(RECORDS / "positive_comparison.json", dict(windows=n, quantities=report, per_window=per_window))
    print(f"POSITIVE windows={n} counts={header['counts']} quantities={json.dumps(report)}", flush=True)
    require(all(stat["equal_count"] == n for stat in report.values()), "STOP: legal-input quantities differ")

    d = capture("03_metrics_d_shift", "metrics", "d_shift", sources)
    require(d.returncode == 1 and d.stderr.decode("utf-8").splitlines()[-1] == "ValueError: window summary differs" and
            not (RECORDS / "metrics_d_shift.json").exists(), "wrong D_mm intake control outcome")
    numeric = numeric_control(arrays, feature_windows, eval_windows, actual, reference, eligible)
    print(f"NUMERIC_NEGATIVE {json.dumps(numeric)}", flush=True)
    bad = capture("04_convert_bad_deletion", "convert", "bad_deletion", sources)
    expected = f"ConvertError: {TARGET}: G_del_mm != D_mm on a deletion"
    require(bad.returncode == 1 and bad.stderr.decode("utf-8").splitlines()[-1].endswith(expected) and
            not (RECORDS / "slice_bad_deletion").exists(), "wrong P2 negative control outcome")
    malformed = {q: dict(stat) for q, stat in report.items()}
    malformed["Hdel"]["max_abs_diff_mm"] = str(malformed["Hdel"]["max_abs_diff_mm"])
    try:
        check_report(malformed, n)
    except ValueError as error:
        p3_error = str(error)
        require(p3_error == "comparison result types or ranges: Hdel", "wrong P3 negative control outcome")
    else:
        raise ValueError("P3 negative control was accepted")
    write_json(RECORDS / "controls.json", dict(d_shift_intake="NOT_EQUAL_AT_INPUT", numeric_control=numeric,
                                               p2_convert_rejection=expected, p3_invalid_format=p3_error,
                                               p3_malformed=malformed))

    for path, digest in sources.items():
        require(sha(path) == digest, f"fixture was altered: {path}")
    for name in frozen_files:
        require(sha(ROOT / name) == frozen["sha256"][name], f"frozen artifact changed: {name}")
    for path in (METRICS, CONVERT, COMMON, CL173 / "__init__.py"):
        print(f"SOURCE_POST {path} sha256={pinned(path)}", flush=True)
    print(f"OVERALL PASS END_TAIPEI {now()}", flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        main()
    else:
        stage, case, expected_sha = sys.argv[1:]
        if stage == "metrics" and case in {"positive", "d_shift"}:
            metrics_child(case, expected_sha)
        elif stage == "convert" and case in {"positive", "bad_deletion"}:
            sys.exit(convert_child(case, expected_sha))
        else:
            raise ValueError("unknown synthetic process configuration")
