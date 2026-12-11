"""A1. Original Bash suite in one disposable working directory."""
from pathlib import Path
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent.parent
V5 = ROOT / "cl801_reviewer_tools_v5"
WORK = HERE / "work/a1"
RECORDS = HERE / "records"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run():
    WORK.mkdir(parents=True, exist_ok=False)
    shutil.copytree(V5 / "selftest", WORK / "selftest")
    saved = (WORK / "selftest/SELFTEST_RESULT_v5.txt").read_text(encoding="utf-8").splitlines()
    script = WORK / "selftest/run_selftest.sh"
    bash = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Git/bin/bash.exe"
    old = None
    for version in ("v5", "v6"):
        shutil.copyfile((V5 if version == "v5" else HERE) / "commit_gate.py", WORK / "commit_gate.py")
        if version == "v6":
            shutil.copyfile(HERE / "review_rules.py", WORK / "review_rules.py")
        # Supply the PC interpreter under the name requested by the unchanged shell script.
        command = """function python3() { T5_ROOT="$(cygpath -aw "$T5_ROOT")" "$CL958_PYTHON" "$@"; }
export -f python3
exec bash selftest/run_selftest.sh"""
        p = subprocess.run([str(bash), "-c", command], cwd=WORK, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, encoding="utf-8",
                           env={**os.environ, "CL958_PYTHON": Path(sys.executable).as_posix(),
                                "LC_ALL": "C", "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE":"1"})
        (RECORDS / f"a1_{version}.txt").write_text(p.stdout, encoding="utf-8")
        print(version, "script", sha(script), "exit observed", p.returncode, "expected 0", flush=True)
        if version == "v5" and (p.returncode or p.stdout.splitlines() != saved):
            print("STOP: v5 baseline differs from stored v5 results; original output preserved", flush=True)
            return 1
        cases = {}
        rawdir = RECORDS / ("a1_" + version + "_cases")
        rawdir.mkdir()
        for line in p.stdout.splitlines():
            case = re.match(r"(?:ok|MISMATCH) (\S+\.md) expected=", line)
            if case:
                filename = "out_" + case[1] + ".txt"
            elif "rerun of filled" in line:
                filename = "out_rerun_good.txt"
            elif "edited filled time" in line:
                filename = "out_edited_time.txt"
            elif "stale draft" in line:
                filename = "out_stale.txt"
            else:
                continue
            src = WORK / "selftest" / filename
            shutil.copyfile(src, rawdir / filename)
            raw = src.read_text(encoding="utf-8")
            flags = re.search(r"(?ms)^flags: \d+\n(.*?)^RESULT:", raw)
            cases[filename] = flags[1].splitlines() if flags else []
        if len(cases) != 29:
            return 1
        if old is not None:
            for key, before in old.items():
                after = cases[key]
                extra = [f for f in after if f not in before]
                print(key, "extra flags", extra, "expected none except M1/M2")
                if any(f not in after for f in before) or any(not re.match(r"P(?:[0-5]|10|11)\b", f) for f in extra):
                    return 1
                if p.returncode and not extra and any("MISMATCH "+key[4:-4]+" " in s for s in p.stdout.splitlines()):
                    return 1
        old = cases
    return 0

if __name__ == "__main__":
    sys.exit(run())
