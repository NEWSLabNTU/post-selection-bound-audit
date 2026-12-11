"""CPU-only generated CL770 target driver. Requires a separately approved fixture pack."""
import argparse
from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = "PRODUCTION_SOURCE_LOCK_r3.json"
SOURCE_SHA = "85c0558283dfd47e3bd98547db2963030ac35d980478693d94e18aac145ef13a"
TEST_BASE = Path("/tmp/cl770_production_recovery_acceptance_01")
FAILURE = "CL770_GENERATED_CONVERSION_FAILURE"
NEGATIVES = {
    "bad_identity": (("native_run_id",), "formal_phases.py", "run_arm",
                     "ValueError: operation names a different run"),
    "bad_persisted": (("persisted", "store", "sha256"), "formal_recovery.py", "check_persisted",
                      "ValueError: pinned bytes differ"),
    "bad_consumption": (("recovery_evidence", "registry_files", "started", "sha256"),
                        "formal_recovery.py", "check_persisted", "ValueError: pinned bytes differ"),
    "bad_failed_process": (("recovery_evidence", "failure_files", "process", "sha256"),
                           "formal_recovery.py", "check_failed_conversion", "ValueError: pinned bytes differ"),
    "decision_after_recovery": (None, "formal_phases.py", "complete_pair",
                                "amendment01.common.IntegrityError: stage artifact escaped the restricted root"),
    "terminal_after_recovery": (None, "formal_phases.py", "complete_pair",
                                "amendment01.common.IntegrityError: stage artifact escaped the restricted root"),
}


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_bytes())


def put(path, data):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(data, stream, sort_keys=True, separators=(",", ":"))
        stream.write("\n")


def ref(path):
    return {"path": str(path), "sha256": sha(path)}


def bound(pin, root):
    path = Path(pin["path"])
    check(path.is_absolute() and path.is_relative_to(root) and path.resolve(strict=True) == path
          and path.is_file() and sha(path) == pin["sha256"], "file pin differs or escapes its generated role")
    return path


def package():
    check(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode, "use -I -B -X utf8")
    check(sha(ROOT / SOURCE) == SOURCE_SHA, "production source-lock digest differs")
    sources = load(ROOT / SOURCE)["sources"]
    for name, proof in sources.items():
        bound({"path": str(ROOT / name), "sha256": proof["sha256"]}, ROOT)
    sys.path.insert(0, str(ROOT))
    return sources


def module(name, sources):
    loaded = importlib.import_module(name)
    filename = name + ".py"
    check(Path(loaded.__file__).resolve() == ROOT / filename
          and sha(loaded.__file__) == sources[filename]["sha256"], "loaded a different production module")
    return loaded


def command(site, operation):
    return [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "production_entry.py"),
            "--site", site["path"], "--site-sha", site["sha256"], "--operation", operation["path"],
            "--operation-sha", operation["sha256"], "--source-lock-sha", SOURCE_SHA]


def run_root(path):
    check(sys.platform == "linux" and os.uname().nodename.split(".")[0] == "newslab-server-241",
          "target host differs")
    check(os.environ.get("CUDA_VISIBLE_DEVICES") == "", "CUDA must be hidden")
    check(path.parent == TEST_BASE and re.fullmatch(r"[a-zA-Z0-9_-]{1,40}", path.name)
          and path.resolve(strict=True) == path and ROOT.is_relative_to(path / "package"),
          "session or deployed package is outside generated scratch")


def fault_worker(args, sources, site, op_ref, root, op, command_line):
    phases = module("formal_phases", sources)
    entry = module("production_entry", sources)

    def fail_at_conversion(runtime, identity, score, cache, features, metadata, out):
        arm = root / "work/first" / op["arm"]
        check(Path(score) == arm / "score/native" and Path(out) == arm / "reconcile/slice"
              and all((Path(score) / name).is_file() for name in
                      ("score.persisted.json", "store.persisted.json", "store.npz"))
              and (arm / "t6/receipt.json").is_file() and not Path(out).exists(),
              "did not reach original post-score converter call")
        put(root / "observations/fault_waypoint.json", {
            "pid": os.getpid(), "source": ref(ROOT / "formal_phases.py"),
            "operation": op_ref, "site": site, "store": ref(Path(score) / "store.npz"),
            "score_receipt": ref(Path(score) / "score.persisted.json"),
            "store_receipt": ref(Path(score) / "store.persisted.json"),
            "t6": ref(arm / "t6/receipt.json"), "destination": str(out)})
        raise OSError(FAILURE)

    phases.convert_and_reconcile = fail_at_conversion
    sys.argv = command_line[5:] + ["--parent-sha", args.fault_worker]
    return entry.main()


def changed(base, path):
    value = deepcopy(base)
    leaf = value
    for key in path[:-1]:
        leaf = leaf[key]
    before = leaf[path[-1]]
    leaf[path[-1]] = "generated-different-run" if path[-1] == "native_run_id" else "0" * 64
    check(leaf[path[-1]] != before, "negative premise was not changed")
    return value


def judge(name, stderr):
    path, file, function, reason = NEGATIVES[name]
    frames = re.findall(r'^  File "([^"]+)", line (\d+), in (\w+)$', stderr, re.M)
    chain = [(f, func) for f, _, func in frames]
    check(stderr.rstrip().splitlines()[-1:] == [reason] and (str(ROOT / file), function) in chain,
          "unrelated rejection or missing expected production stage")
    if name in {"bad_persisted", "bad_consumption", "bad_failed_process"}:
        role = {"bad_persisted": "exact_files(persisted, paths)",
                "bad_consumption": 'exact_files(op["recovery_evidence"]["registry_files"], events)',
                "bad_failed_process": "exact_files(refs, paths)"}[name]
        check((str(ROOT / "formal_recovery.py"), "exact_files") in chain and role in stderr
              and 'pinned(refs[role], under=path.parent)' in stderr, "wrong recovery file group rejected")
    if path is None:
        check("first = producer_pins(root, \"first\")" in stderr
              and "output[arm][stage] = pin(root, receipt)" in stderr
              and (str(ROOT / "amendment01/workflow.py"), "pin") in chain, "strict formal consumer was not reached")
    return {"stage": file + ":" + function, "reason": reason, "frames": frames}


def writer(folder, site, op_ref, closed_status):
    parent = load(folder / "parent.json")
    closed = load(folder / "closed.json")
    actual = load(folder / "actual_environment.json")
    p6 = load(folder / "P6_local_after.json")
    check(parent["argv"] == command(site, op_ref) and parent["site_sha256"] == site["sha256"]
          and parent["operation_sha256"] == op_ref["sha256"] and parent["source_lock_sha256"] == SOURCE_SHA
          and actual["parent_pid"] == parent["parent_pid"] and actual["pid"] == closed["writer_pid"]
          and closed["writers_closed"] is True and closed["status"] == closed_status
          and p6["before_proof_sha256"] == p6["after_local_proof_sha256"] == parent["p6_before_sha256"]
          and p6["writer_close_sha256"] == sha(folder / "closed.json"), "approved native writer/P6 closure not established")
    for channel in ("stdout", "stderr"):
        check(closed[channel + "_sha256"] == sha(folder / (channel + ".txt")), "writer stream SHA differs")
    return {"writer": ref(folder / "closed.json"), "environment": ref(folder / "actual_environment.json"),
            "stderr": ref(folder / "stderr.txt"), "p6": ref(folder / "P6_local_after.json")}


def inventory(path):
    return {str(p): sha(p) for p in sorted(path.rglob("*")) if p.is_file()}


def arm_out(root, arm):
    return root / "work/first" / arm


def lock_observed(root):
    return {**inventory(root / "registry"), **inventory(root / "work/first"),
            **inventory(root / "work/operations")}


def successful(root, name):
    path = root / "observations" / (name + ".json")
    record = load(path)
    check(record["case"] == name, "wrong matched successful operation")
    for key in ("writer", "environment", "stderr", "p6"):
        bound(record[key], root / "work/operations" / name)
    check(load(record["writer"]["path"])["status"] == 0, "matched operation did not pass")
    return ref(path)


def paired_control(root, name):
    premise = NEGATIVES[name][0]
    if premise:
        return successful(root, "recover")
    healthy = root.with_name(root.name.removesuffix("-fault") + "-healthy")
    check(healthy.resolve(strict=True) == healthy, "canonical paired healthy root missing")
    check(sha(healthy / "staging/comparison_recipe.json") == sha(root / "staging/comparison_recipe.json"),
          "healthy and fault chains did not use identical generated recipe, B3 metadata, scenes and cache")
    return successful(healthy, "healthy_" + name.split("_")[0])


def drive(args, sources, site, op_ref, root, op, cmd):
    name = args.case
    obs, work = root / "observations", root / "work"
    folder = work / "operations" / op["operation_id"]
    check(not folder.exists() and not (obs / (name + ".json")).exists(), "operation must never be resent")
    before = lock_observed(root)
    old_registry = set((root / "registry").iterdir())
    negative = name in NEGATIVES
    baseline = None
    if negative:
        baseline = paired_control(root, name)
        premise = NEGATIVES[name][0]
        if premise:
            reference = load(root / "control/recover.json")
            expected = changed(reference, premise)
            expected["operation_id"] = name
            check(op == expected and load(baseline["path"])["operation"] == ref(root / "control/recover.json"),
                  "negative differs from the successful operation in more than its declared premise")
        else:
            check(op["phase"] == name.split("_")[0]
                  and not (arm_out(root, "M_X") / "reconcile/receipt.json").exists()
                  and (root / "work/operations/recover/recovery_review.json").is_file(),
                  "strict consumer case lacks the missing-original-receipt premise")
    out = obs / (name + ".stdout.txt")
    if name == "seed_failure":
        entry, real_launch = module("production_entry", sources), subprocess.Popen

        def launch(child, *pos, **kw):
            check(child[:-2] == cmd and child[-2] == "--parent-sha", "unexpected generated fault child")
            routed = [*cmd[:5], str(Path(__file__).resolve()), "--root", str(root), "--case", name,
                      "--site-sha", site["sha256"], "--operation-sha", op_ref["sha256"], "--fault-worker", child[-1]]
            return real_launch(routed, *pos, **kw)

        argv = sys.argv
        sys.argv, subprocess.Popen = cmd[5:], launch
        try:
            with out.open("x", encoding="utf-8") as stream, redirect_stdout(stream):
                rc = entry.main()
        finally:
            sys.argv, subprocess.Popen = argv, real_launch
    else:
        with out.open("xb") as stdout, (obs / (name + ".stderr.txt")).open("xb") as stderr:
            rc = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr, check=False).returncode
    status = load(out)
    failure = name == "seed_failure" or negative
    check(rc == (2 if failure else 0), "public return code differs")
    if name == "healthy_decision":
        check(set(status) == {"append"} and type(status["append"]) is bool, "decision did not reach original trigger")
    elif name == "healthy_terminal":
        check(status in ({"status": "pass"}, {"status": "pending"}), "terminal route did not reach original consumer")
    else:
        check(status == {"status": "integrity_stop" if failure else "pass"}, "public case status differs")
    evidence = writer(folder, site, op_ref, 2 if failure else 0)
    check(all(Path(p).is_file() and sha(p) == digest for p, digest in before.items()), "original artifacts changed")
    registry = set((root / "registry").iterdir())
    spend = op["phase"] in {"scoring", "f3"}
    check(old_registry <= registry and len(registry - old_registry) == int(spend), "purpose consumption count differs")
    if not spend:
        check(inventory(root / "work/first") == {p: h for p, h in before.items() if Path(p).is_relative_to(work / "first")},
              "non-spending operation changed the original arm stage tree")
    if name == "seed_failure":
        arm = arm_out(root, op["arm"])
        mark = load(obs / "fault_waypoint.json")
        closed = load(folder / "closed.json")
        process = load(arm / "reconcile/process.json")
        check(mark["pid"] == process["pid"] == closed["writer_pid"] and mark["operation"] == op_ref
              and bound(mark["source"], ROOT) == ROOT / "formal_phases.py" and process["rc"] == 1
              and process["stage"] == "reconcile" and not (arm / "reconcile/receipt.json").exists()
              and not (arm / "seal").exists() and process["previous_receipt"]["sha256"] == mark["t6"]["sha256"]
              and all(bound(mark[key], arm) for key in ("store", "score_receipt", "store_receipt", "t6")),
              "seed did not reach the real post-score converter in the original worker")
        raw = arm / "reconcile/process_streams/stderr.txt"
        check(process["stderr_sha256"] == sha(raw) and raw.read_text().rstrip().endswith("OSError: " + FAILURE),
              "private failure was not the injected conversion error")
        evidence.update(waypoint=ref(obs / "fault_waypoint.json"), failure=ref(raw))
    if name in {"seed_failure", "healthy_score", "score_y"}:
        arm = arm_out(root, op["arm"])
        native = arm / "score/native"
        store = load(native / "store.persisted.json")
        close = load(arm / "score/truth_closed.json")
        check(store["scorer_binding"]["mode"] == "original_cl100" and store["store_sha256"] == sha(native / "store.npz")
              and store["windows"] == store["label_window_reads"] == close["reads"] == close["unique_windows"] == 40
              and close["opened_handles"] == 1, "original scoring/store/closure evidence differs")
        evidence.update(native_store=ref(native / "store.persisted.json"), truth_close=ref(arm / "score/truth_closed.json"))
        if name != "seed_failure":
            for leaf in ("score", "t6", "reconcile", "seal"):
                evidence[leaf] = ref(arm / leaf / "receipt.json")
    if name == "recover":
        review = load(folder / "recovery_review.json")
        result = bound({"path": str(folder / review["offline_result"]["path"]),
                        "sha256": review["offline_result"]["sha256"]}, folder)
        numeric = load(result)
        check(review["status"] == "review_pending" and review["formal_consumable"] is False
              and review["publishable"] is False and numeric["status"] == "pass" and numeric["windows"] == 40
              and numeric["keys_and_order_checked"] and numeric["structural_zeros_checked"]
              and all(numeric["comparison"][metric]["equal_count"] == 40
                      and 0 <= numeric["comparison"][metric]["max_abs_diff_mm"] <= 1e-9
                      for metric in ("J", "H", "Hdel")) and not list(folder.glob("**/truth_opened.json")),
              "offline review, all three numerical checks or no-read boundary differs")
        evidence["review"] = ref(folder / "recovery_review.json")
    if negative:
        evidence.update(judge(name, (folder / "stderr.txt").read_text(encoding="utf-8")),
                        matched_positive=baseline, mutated_premise=NEGATIVES[name][0] or
                        ["work/first/M_X/reconcile/receipt.json"])
    if root.name.endswith("-fault"):
        check(not any((work / item).exists() for item in
                      ("trigger_control", "terminal_report.json", "P6_FINAL_CLOSED.json")),
              "fault branch crossed a formal output boundary")
    put(obs / (name + ".json"), {"case": name, "operation": op_ref, "status": status,
                                "original_pins_preserved": len(before), **evidence})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--case", required=True)
    parser.add_argument("--site-sha", required=True)
    parser.add_argument("--operation-sha", required=True)
    parser.add_argument("--fault-worker")
    args = parser.parse_args()
    root = args.root
    run_root(root)
    sources = package()
    check(re.fullmatch(r"[a-z0-9_]{1,50}", args.case), "invalid step name")
    control = root / "control"
    site = {"path": str(control / "site.json"), "sha256": args.site_sha}
    op_ref = {"path": str(control / (args.case + ".json")), "sha256": args.operation_sha}
    site_obj = load(bound(site, control))
    approval = load(bound(site_obj["generated_campaign"], control))
    check(approval["schema"] == "cl770-generated-campaign-v2" and approval["source_lock_sha256"] == SOURCE_SHA
          and approval["generated_only"] is True and approval["fixture_root"] == str(root)
          and approval["driver_sha256"] == sha(__file__)
          and approval["generator_sha256"] == sha(ROOT / "generate_recovery_fixture.py")
          and approval["generation_sha256"] == sha(root / "staging/GENERATION.json")
          and args.case in approval["steps"], "no generated campaign authorization for this operation")
    check(site_obj["control_root"] == str(control) and site_obj["output_root"] == str(root / "work")
          and site_obj["fixed_registry"] == str(root / "registry")
          and all(Path(p).is_relative_to(root / "inputs") for p in site_obj["input_roots"])
          and Path(site_obj["truth_root"]).is_relative_to(root / "inputs"), "site escaped generated roots")
    op = load(bound(op_ref, control))
    check(op["operation_id"] == args.case, "requested operation identity differs")
    if op["phase"] in {"f3", "scoring"}:
        registration = load(bound(op["registration"], control))
        truth = Path(registration["truth"]["path"])
        check(registration["generated_only"] is True and truth.parent == root / "inputs/truth"
              and truth.name == op["arm"] + ".h5", "operation would not use the generated H5")
    cmd = command(site, op_ref)
    if args.fault_worker:
        check(args.case == "seed_failure", "fault worker is limited to the seed")
        return fault_worker(args, sources, site, op_ref, root, op, cmd)
    drive(args, sources, site, op_ref, root, op, cmd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
