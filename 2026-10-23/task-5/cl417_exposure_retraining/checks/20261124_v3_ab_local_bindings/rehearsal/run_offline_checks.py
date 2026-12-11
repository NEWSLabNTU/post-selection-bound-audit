"""Run the frozen offline cases on the point-named local fixture files."""
import base64
import copy
import json

from judge_ab import judge
from observe_ab import read_json
from preflight_ab import PACK, sha256, verify_sources


def read(path):
    return read_json((PACK / path).read_bytes())


def change(record, path, value):
    for part in path[:-1]:
        record = record[part]
    if record[path[-1]] == value:
        raise ValueError("negative case did not change its declared field")
    record[path[-1]] = value


def mutation(reference, case):
    rec = copy.deepcopy(reference)
    if "path" not in case:
        return rec
    key = case.get("raw")
    if key is None:
        change(rec, case["path"], case["value"])
        return rec
    document = read_json(base64.b64decode(rec["raw_b64"][key], validate=True))
    change(document, case["path"], case["value"])
    updated = json.dumps(document, ensure_ascii=True, indent=2, sort_keys=True).encode() + b"\n"
    rec["raw_b64"][key] = base64.b64encode(updated).decode("ascii")
    # Updating the enclosing hash retains transport integrity. The case changes one semantic field.
    event_type = {"initial_record": "initial_state_recorded", "first_forward": "initial_state_first_forward"}[key]
    event = next(e for e in rec["events"] if e["kind"] == event_type)
    event["record_sha256"] = sha256(updated)
    return rec


def main():
    config = read("shadow_config.json")
    pins = read("rehearsal/source_pins.json")
    cases = read("rehearsal/cases_ab.json")
    observation = read("fixtures/observations.json")
    synthetic = (PACK / "fixtures/synthetic_inputs.json").read_bytes()
    bound = observation["isolation_observation"]["launch_inputs"]["config"]["blob_b64"]
    claimed_data_sha = read_json(base64.b64decode(bound, validate=True))["data_sha256"]
    actual_data_sha = sha256(synthetic)
    print(f"synthetic data digest: observed={actual_data_sha} expected={claimed_data_sha}", flush=True)
    if actual_data_sha != claimed_data_sha:
        return 1

    diagnostics = verify_sources()
    for role, path, observed, expected, status in diagnostics:
        print(json.dumps({"role": role, "path": path, "observed": observed, "expected": expected, "status": status}))
    if any(line[-1] == "FAIL" for line in diagnostics):
        return 1
    missing = sum(line[-1] == "PENDING" for line in diagnostics)

    failed = 0
    for case in cases:
        observed, checks = judge(mutation(observation, case), config, pins)
        expected = dict.fromkeys(observed, "PASS")
        expected.update(case["expected"])
        ok = observed == expected
        failed += not ok
        print(json.dumps({"case": case["id"], "observed": observed, "expected": expected, "match": ok, "details": checks}))
    print(f"OFFLINE_REVIEW cases={len(cases)} failed={failed} static_pins={len(diagnostics)} missing={missing} live_acceptances=0")
    return int(bool(failed))


if __name__ == "__main__":
    raise SystemExit(main())
