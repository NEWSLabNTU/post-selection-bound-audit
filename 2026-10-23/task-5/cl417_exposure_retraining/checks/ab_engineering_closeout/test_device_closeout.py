"""Run frozen single-field cases through the revised offline checker."""
import base64
import copy
import hashlib
import json
from pathlib import Path

from check_shared_r2 import check


HERE = Path(__file__).resolve().parent


def main():
    original = json.loads((HERE / "device_observation_fixture.json").read_bytes())
    cases = json.loads((HERE / "device_cases.json").read_bytes())
    for trial in cases:
        result = copy.deepcopy(original)
        field = trial.get("field")
        if field:
            *parent, key = field
            current = result
            for part in parent:
                current = current[part]
            if trial.get("mutation") == "native_event_bdf":
                frame = current[key]
                events = [json.loads(line) for line in base64.b64decode(frame["raw_b64"]).splitlines()]
                events[0]["bus_id"] = trial["replacement"]
                raw = b"\n".join(json.dumps(row, sort_keys=True).encode() for row in events)
                frame.update(raw_b64=base64.b64encode(raw).decode(), bytes=len(raw),
                             sha256=hashlib.sha256(raw).hexdigest())
            else:
                current[key] = trial["replacement"]
        verdict = check(result)
        actual_failure = sorted(key for key, value in verdict["checks"].items() if not value["ok"])
        comparable = [verdict["status"], actual_failure, verdict.get("missing", [])]
        expected = [trial["status"], trial.get("failures", []), trial.get("missing", [])]
        record = {"case": trial["case"], "observed": comparable, "expected": expected, "detail": verdict}
        print(json.dumps(record, sort_keys=True), flush=True)
        if comparable != expected:
            raise ValueError(trial["case"])
    print(f"DEVICE_CLOSEOUT cases={len(cases)} failures=0 scope=synthetic-only")


if __name__ == "__main__":
    main()
