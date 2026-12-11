"""Run only the isolated import, strict judge and deterministic synthetic input generation."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from target_recovery_cases import NEGATIVES, check, judge, load, module, package, put, sha
from generate_recovery_fixture import assets


def frame(path, function, source):
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    line = next(i for i, text in enumerate(lines, 1) if text.strip() == source)
    return f'  File "{ROOT / path}", line {line}, in {function}\n    {source}\n'


def diagnoses():
    fake = "Traceback (most recent call last):\nValueError: interpreter or isolation differs\n"
    false_matches = 0
    for name in NEGATIVES:
        try:
            judge(name, fake)
        except ValueError:
            false_matches += 1
    check(false_matches == len(NEGATIVES), "generic early refusal still passes")
    trace = "Traceback (most recent call last):\n" + frame(
        "formal_phases.py", "run_arm", 'check(candidate["access_registry"] == site["fixed_registry"] == str(registry) and op["native_run_id"] == ident.native_run_id,')
    trace += "ValueError: operation names a different run\n"
    check(judge("bad_identity", trace)["stage"] == "formal_phases.py:run_arm", "expected judge witness rejected")
    trace = "Traceback (most recent call last):\n" + frame(
        "formal_recovery.py", "check_persisted", "exact_files(persisted, paths)") + frame(
        "formal_recovery.py", "exact_files", "pinned(refs[role], under=path.parent)")
    trace += "ValueError: pinned bytes differ\n"
    check(judge("bad_persisted", trace)["reason"] == "ValueError: pinned bytes differ", "file group rejected")
    try:
        judge("bad_consumption", trace)
    except ValueError:
        return {"early_stops_rejected": false_matches, "specific_examples_accepted": 2,
                "same_reason_wrong_role_rejected": 1}
    raise ValueError("wrong pin role was accepted")


def main():
    check(len(sys.argv) == 2 and (ROOT / "local_evidence").exists(), "local scope directory not frozen")
    output = Path(sys.argv[1]).resolve()
    check(output.parent == ROOT / "local_evidence" and not output.exists(), "exclusive local output required")
    output.mkdir()
    sources = package()
    phases = module("formal_phases", sources)
    imports = {"formal_phases": sha(phases.__file__), "production_entry": sha(module("production_entry", sources).__file__)}
    judge_result = diagnoses()
    prefix = output / "receipt_diagnostic"
    for arm in ("M_X", "M_Y"):
        stage = prefix / "first" / arm / "identity"
        stage.mkdir(parents=True)
        put(stage / "receipt.json", {"fixture_placeholder": True})
    for arm, pins in phases.producer_pins(prefix, "first").items():
        check(tuple(pins) == ("identity",), "normal producer did not read only its actual prefix: " + arm)
    for arm in ("M_X", "M_Y"):
        for name in phases.evidence.STAGES[1:]:
            folder = prefix / "first" / arm / name
            if arm == "M_X" and name == "seal":
                continue
            folder.mkdir()
            if not (arm == "M_X" and name == "reconcile"):
                put(folder / "receipt.json", {"fixture_placeholder": True})
    try:
        phases.producer_pins(prefix, "first")
    except ValueError as exc:
        check(str(exc) == "stage artifact escaped the restricted root", "wrong collector refusal")
    else:
        raise ValueError("strict collector accepted a started stage with missing receipt")
    recovered = phases.producer_pins(prefix, "first", failed_reconcile_arm="M_X")
    check(tuple(recovered["M_X"]) == ("identity", "f3", "score", "t6")
          and tuple(recovered["M_Y"]) == phases.evidence.STAGES, "R1 collector did not isolate its named exception")
    result = assets(output)
    generated = load(result["path"])
    report = {"isolated_imports": imports, "judge": judge_result, "generation": result,
              "receipt_prefix": {"open_prefix": "pass", "strict_missing_started": "refused", "named_R1_exception": "pass"},
              "registered_matched_recordings": generated["matched_recordings"], "windows": generated["windows"],
              "b3": load(generated["b3"]["path"]), "files": len(generated["files"]),
              "performed_target_host_run": False, "performed_production_operation": False}
    put(output / "LOCAL_DIAGNOSTIC.json", report)
    print(f"LOCAL_GENERATION_PASS windows={report['windows']} matched={report['registered_matched_recordings']} "
          f"files={report['files']} early_stops={judge_result['early_stops_rejected']}")


if __name__ == "__main__":
    main()
