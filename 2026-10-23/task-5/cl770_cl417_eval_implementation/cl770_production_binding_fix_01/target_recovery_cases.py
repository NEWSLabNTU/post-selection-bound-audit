"""Unexecuted 241 acceptance driver. One separately approved generated case per call."""
import argparse
from contextlib import redirect_stdout
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
TEST_BASE = Path("/tmp/cl770_production_recovery_acceptance_01")
FAILURE = "CL770_GENERATED_CONVERSION_FAILURE"
CASES = {"healthy_score": ("scoring", 0, "pass"), "seed_failure": ("scoring", 2, "integrity_stop"),
         "recover": ("offline_reconcile", 0, "pass"), "bad_identity": ("offline_reconcile", 2, "integrity_stop"),
         "bad_persisted": ("offline_reconcile", 2, "integrity_stop"), "bad_consumption": ("offline_reconcile", 2, "integrity_stop"),
         "bad_failed_process": ("offline_reconcile", 2, "integrity_stop"),
         "decision_after_recovery": ("decision", 2, "integrity_stop"), "release_after_recovery": ("p6_final", 2, "integrity_stop")}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(data)
    return h.hexdigest()


def ref(pin, parent):
    path = Path(pin["path"])
    check(path.is_absolute() and path.is_relative_to(parent) and path.resolve(strict=True) == path
          and path.is_file() and sha(path) == pin["sha256"], "target test input is not pinned inside its case")
    return path


def load(path):
    return json.loads(path.read_bytes())


def admit(path, wanted, name):
    check(os.name == "posix" and os.uname().nodename.split(".")[0] == "newslab-server-241", "target host differs")
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "", "generated acceptance is CPU-only")
    path = ref({"path": path, "sha256": wanted}, TEST_BASE)
    manifest = load(path)
    case = Path(manifest["fixture_root"])
    check(case.parent == TEST_BASE and re.fullmatch(r"[A-Za-z0-9_-]+", case.name) and case.resolve(strict=True) == case
          and manifest["schema"] == "cl770-generated-recovery-case-v1" and manifest["case"] == name,
          "wrong isolated case")
    control, output, registry, inputs = (case / part for part in ("control", "work", "registry", "inputs"))
    generated = load(ref(manifest["generation_proof"], control))
    check(generated["source"] == "generated_only" and generated["fixture_root"] == str(case)
          and generated["input_roots"] and all(Path(p).is_relative_to(inputs) for p in generated["input_roots"]),
          "generated-only declaration missing")
    site = load(ref(manifest["site"], control))
    op = load(ref(manifest["operation"], control))
    check(site["control_root"] == str(control) and site["output_root"] == str(output)
          and site["fixed_registry"] == str(registry) and site["input_roots"] == generated["input_roots"]
          and Path(site["truth_root"]).is_relative_to(inputs), "production paths escape synthetic case")
    check(op["phase"] == CASES[name][0], "wrong one-purpose phase")
    if op["phase"] == "scoring":
        reg = load(ref(op["registration"], control))
        check(Path(reg["truth"]["path"]).is_relative_to(inputs)
              and reg["truth"]["authority_container_sha256"] in generated["synthetic_h5_digests"],
              "scoring seed is not an explicitly generated H5")
    check(sha(ROOT / "production_entry.py") == manifest["entry_sha256"]
          and sha(ROOT / "PRODUCTION_SOURCE_LOCK_r3.json") == manifest["source_lock_sha256"]
          and sha(ROOT / "ACCEPTANCE_PLAN_241_RECOVERY_DRAFT.md") == manifest["plan_sha256"]
          and sha(Path(__file__).resolve()) == manifest["driver_sha256"],
          "final entry/source lock differs")
    return manifest, case, output, op


def entry_arguments(manifest):
    return ["--site", manifest["site"]["path"], "--site-sha", manifest["site"]["sha256"],
            "--operation", manifest["operation"]["path"], "--operation-sha", manifest["operation"]["sha256"],
            "--source-lock-sha", manifest["source_lock_sha256"]]


def fault_worker(args, manifest, output, op):
    import formal_phases
    import production_entry
    hits = 0

    def fail_at_conversion(runtime, identity, score, cache, features, metadata, out):
        nonlocal hits
        hits += 1
        target = output / op["pair"] / op["arm"]
        check(hits == 1 and Path(score) == target / "score/native" and Path(out) == target / "reconcile/slice"
              and all((Path(score) / name).is_file() for name in ("score.persisted.json", "store.persisted.json", "store.npz"))
              and (target / "t6/receipt.json").is_file(), "fault did not reach the post-score conversion")
        raise OSError(FAILURE)

    formal_phases.convert_and_reconcile = fail_at_conversion
    sys.argv = [str(ROOT / "production_entry.py"), *entry_arguments(manifest), "--parent-sha", args.fault_worker]
    return production_entry.main()


def drive(args, manifest, case, output, op):
    command = [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "production_entry.py"), *entry_arguments(manifest)]
    log_root = case / "observations"
    check(log_root.resolve(strict=True) == log_root and log_root.is_dir(), "observation root differs")
    before = {item["path"]: item["sha256"] for item in manifest["preserve"]}
    check(before and len(before) == len(manifest["preserve"]), "preservation manifest differs")
    for item in manifest["preserve"]:
        ref(item, case)
    registry = case / "registry"
    check(registry.resolve(strict=True) == registry and registry.is_dir(), "test registry escapes")
    old_entries = {item.name for item in registry.iterdir()}
    if args.case == "seed_failure":
        # The real parent still performs scope/P6/launch capture. Only its
        # generated scoring child receives the deliberately failing converter.
        import production_entry
        launch = subprocess.Popen

        def replace_case_child(cmd, *p, **kwargs):
            check(cmd == command + ["--parent-sha", cmd[-1]], "unexpected worker command in generated fault case")
            changed = [*command[:5], str(Path(__file__).resolve()), "--case", args.case, "--manifest", args.manifest,
                       "--manifest-sha", args.manifest_sha, "--fault-worker", cmd[-1]]
            return launch(changed, *p, **kwargs)

        sys.argv = command[5:]
        subprocess.Popen = replace_case_child
        try:
            with (log_root / (args.case + ".stdout.txt")).open("x", encoding="utf-8") as stream, redirect_stdout(stream):
                rc = production_entry.main()
        finally:
            subprocess.Popen = launch
        target = output / op["pair"] / op["arm"] / "reconcile"
        failed = load(target / "process.json")
        check(failed["rc"] == 1 and not (target / "receipt.json").exists()
              and FAILURE in (target / "process_streams/stderr.txt").read_text(encoding="utf-8"),
              "injected fault did not reproduce a real missing receipt")
    else:
        with (log_root / (args.case + ".stdout.txt")).open("xb") as stdout, \
                (log_root / (args.case + ".stderr.txt")).open("xb") as stderr:
            rc = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr, check=False).returncode
    answer = load(log_root / (args.case + ".stdout.txt"))
    _, wanted_rc, wanted_status = CASES[args.case]
    check(rc == wanted_rc and answer == {"status": wanted_status}, "public case disposition differs")
    check(all(sha(Path(path)) == pin for path, pin in before.items()), "protected failure/score/registry bytes changed")
    new_entries = {item.name for item in registry.iterdir()}
    added = 1 if args.case in {"healthy_score", "seed_failure"} else 0
    check(old_entries <= new_entries and len(new_entries - old_entries) == added, "scoring consumption cardinality differs")
    if args.case == "recover":
        review = load(output / "operations" / op["operation_id"] / "recovery_review.json")
        check(review["status"] == "review_pending" and review["formal_consumable"] is False and review["publishable"] is False
              and sha(output / "operations" / op["operation_id"] / review["offline_result"]["path"]) ==
                  review["offline_result"]["sha256"], "recovered evidence changed disposition")
    if args.case != "healthy_score":
        check(not any((output / name).exists() for name in ("trigger_control", "terminal_report.json",
                          "P6_FINAL_CLOSED.json")), "a test authorized a formal output")
    print(json.dumps({"case": args.case, "observed": wanted_status, "expected": wanted_status,
                      "preserved_pins": len(before)}, sort_keys=True))
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=CASES, required=True)
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--manifest-sha", required=True)
    parser.add_argument("--fault-worker")
    args = parser.parse_args()
    manifest, case, output, op = admit(args.manifest, args.manifest_sha, args.case)
    if args.fault_worker:
        check(args.case == "seed_failure", "fault role is restricted")
        sys.exit(fault_worker(args, manifest, output, op))
    sys.exit(drive(args, manifest, case, output, op))
