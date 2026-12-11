"""Freeze production bytes and future test script pins without running a target phase."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
CHANGED = ("formal_contract.py", "formal_phases.py")
NEW = "formal_recovery.py"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def put(name, data):
    with (ROOT / name).open("xb") as stream:
        stream.write(data)
    return sha(data)


def main():
    base = json.loads((ROOT / "records/baseline.json").read_bytes())["copies"]
    rows = {}
    changes = []
    for name, proof in sorted(base.items()):
        previous = T5 / proof["path"]
        prior = previous.read_bytes()
        path = ROOT / name
        data = path.read_bytes()
        old, actual = sha(prior), sha(data)
        expected_changed = name in CHANGED
        print(f"{name} inherited_now={old} inherited_expected={proof['sha256']} draft={actual} expected_changed={expected_changed}")
        if old != proof["sha256"] or (actual != old) != expected_changed:
            raise ValueError("unexpected baseline difference: " + name)
        rows[name] = dict(proof, sha256=actual)
        if name.endswith(".py"):
            ast.parse(data, filename=name)
        if expected_changed:
            changes.extend(difflib.unified_diff(prior.decode("utf-8").splitlines(keepends=True),
                           data.decode("utf-8").splitlines(keepends=True),
                           fromfile="prep01/" + name, tofile="fix01/" + name))
    data = (ROOT / NEW).read_bytes()
    ast.parse(data, filename=NEW)
    changes.extend(difflib.unified_diff([], data.decode("utf-8").splitlines(keepends=True),
                   fromfile="/dev/null", tofile="fix01/" + NEW))
    rows[NEW] = {"path": None, "sha256": sha(data)}
    tooling = {}
    for name in ("target_recovery_cases.py", "diagnose_reentry.py"):
        source = (ROOT / name).read_bytes()
        ast.parse(source, filename=name)
        tooling[name] = sha(source)
    diff = put("PRODUCTION_RECOVERY_DIFF_01.patch", "".join(changes).encode("utf-8"))
    status = {"status": "local_deterministic_path_and_static_source_only",
              "previous_source_lock": "3a365f4908d1edf8ad7fbbff472f7ec65542770e96d7bf7201c9ddd0079de172",
              "sources": rows, "state": "target_and_formal_authority_pending",
              "changed_predecessor_sources": list(CHANGED), "new_source": NEW, "diff_sha256": diff, "tools": tooling}
    lock = put("PRODUCTION_SOURCE_LOCK_r3.json", (json.dumps(status, sort_keys=True, indent=2) + "\n").encode())
    print(json.dumps({"result": "STATIC_PASS", "source_count": len(rows), "changed": list(CHANGED) + [NEW],
                      "lock_sha256": lock, "source_diff_sha256": diff, "tools": tooling}, sort_keys=True))


if __name__ == "__main__":
    main()
