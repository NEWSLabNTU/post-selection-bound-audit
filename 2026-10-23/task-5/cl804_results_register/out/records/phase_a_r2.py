"""Record identities before starting acceptance and preserve first stdout/stderr verbatim."""
import datetime
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

R = Path(__file__).resolve().parent
O = R.parent
FILES = ["ACCEPTANCE_PLAN_r2.md","selftest/acceptance.py","build_register.py","validate_register.py",
         "make_tables.py","records/input_snapshot.py","records/phase_a_r2.py"]


def state():
    return {s: hashlib.sha256((O / s).read_bytes()).hexdigest() for s in FILES}


def save(name, value):
    with (R / name).open("x",encoding="utf8") as f:
        json.dump(value,f,indent=2,ensure_ascii=False)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


if __name__ == "__main__":
    start = state()
    save("A_before.json", {"time":now(),"sha256":start})
    with (R / "A_first.txt").open("xb") as log:
        proc = subprocess.run([sys.executable,"-B",str(O / FILES[1])], stdout=log, stderr=subprocess.STDOUT,
                              env=dict(os.environ,PYTHONIOENCODING="utf-8"))
    end = state()
    save("A_after.json", {"time":now(),"exit":proc.returncode,"expected_sha256":start,"observed_sha256":end})
    print((R / "A_first.txt").read_text(encoding="utf8"))
    sys.exit(proc.returncode or int(start != end))

