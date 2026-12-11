"""Run the existing S13 local checks, retaining first outputs even on failure."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

home = Path(__file__).resolve().parent
out = home / sys.argv[1]
out.mkdir()
pins = json.loads((home / "PRE_RUN_PINS.json").read_bytes())
for name, digest in pins.items():
    if hashlib.sha256((home / name).read_bytes()).hexdigest() != digest:
        raise ValueError("source pin mismatch: " + name)
completed = []
for stage in ("build_target_package", "check_package", "check_authority_evidence", "check_lifetime"):
    argv = [sys.executable, "-B", str(home / (stage + ".py"))]
    with (out / (stage + ".stdout")).open("xb") as stdout, (out / (stage + ".stderr")).open("xb") as stderr:
        result = subprocess.run(argv, cwd=home, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr)
    (out / (stage + ".exit")).write_text(str(result.returncode))
    print(stage, result.returncode, flush=True)
    if result.returncode:
        raise SystemExit(result.returncode)
    completed.append(stage)
package = json.loads((home / "PACKAGE_CHECK_RESULT.json").read_bytes())
authority = json.loads((home / "AUTH_EVIDENCE_RESULT.json").read_bytes())
last = (out / "check_lifetime.stdout").read_text().splitlines()[-1]
if not last.startswith("S13_LIFETIME "):
    raise ValueError("missing lifetime result")
life = json.loads(last.split(" ", 1)[1])
if any(row["passed"] is not True for row in (package, authority, life)):
    raise ValueError("incomplete offline checks")
(out / "RESULT.json").write_text(json.dumps(dict(passed=True, completed=completed, modes=package["scenarios"],
    package_refusals=package["negative"], authority_rows=authority["rows"], lifetime_rows=life["rows"]), indent=2))
