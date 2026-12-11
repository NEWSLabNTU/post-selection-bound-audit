"""Read the preserved unit observations without executing either candidate."""
import hashlib
import json
from pathlib import Path


root = Path(__file__).resolve().parent
unit = root.parent / "cl827_unit_s1"
old = root.parent / "cl827_unit"


def equal(label, observed, expected):
    print(json.dumps(dict(check=label, expected=expected, observed=observed)), flush=True)
    if observed != expected:
        raise ValueError(label)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


equal("unit plan at run", digest(unit / "pre_run_plan.json"),
      (unit / "pre_run_plan.sha256").read_text().split()[1])
equal("original fixture retained", digest(old / "test_exit_evidence_revision11.py"),
      "e426627fd6cba3187c8457c022884e09518e0def1f23ab8c2d8427d1aefcbe1a")
equal("inherited checks output retained verbatim", (unit / "old_checks.stdout").read_bytes() ==
      (old / "old_checks.stdout").read_bytes(), True)
for name in ("old_checks", "new_checks"):
    equal(name + " return code", (unit / (name + ".rc")).read_text().strip(), "0")
    equal(name + " stderr bytes", (unit / (name + ".stderr")).stat().st_size, 0)

cases = {}
for line in (unit / "new_checks.stdout").read_text().splitlines():
    if line.startswith("revision "):
        parts = line.split()
        case = (int(parts[1]), int(parts[3]))
        if case in cases:
            raise ValueError("repeated case")
        cases[case] = {}
        continue
    row = json.loads(line)
    equal(f"{case} {row['check']}", row["observed"], row["expected"])
    if row["check"] in cases[case]:
        raise ValueError("duplicate observation")
    cases[case][row["check"]] = row["observed"]
equal("ordered cases", list(cases), [(10, 1), (10, 0), (11, 1), (11, 0)])
for (rev, code), observations in cases.items():
    label = f"revision {rev}, exit {code}"
    equal(label + " second exchange", observations["second exchange disposition"],
          "receipt differs from persisted receipt" if (rev, code) == (10, 1) else None)
    equal(label + " worker", observations["worker calls across generations"], ["A1"])
    envelope = json.loads((unit / f"rev{rev}_exit{code}" / "journal" / "001_A1.receipt.json").read_bytes())
    equal(label + " raw published payload", envelope["payload"], observations["first publication"])
    equal(label + " raw published exit", envelope["payload"].get("child_exitcode"), code or None)
    equal(label + " byte comparison", observations["durable envelope byte-identical"], True)
    if not code:
        equal(label + " actual", observations["normal exit actual bytes identical to child output"], True)
    if (rev, code) == (11, 1):
        equal(label + " removed evidence", observations["removed evidence negative"],
              "missing or wrong durable A1 exit evidence")
