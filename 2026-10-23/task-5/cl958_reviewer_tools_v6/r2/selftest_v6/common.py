import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent.parent
REC = HERE / "records"
WORK = HERE / "work"
V5 = ROOT / "cl801_reviewer_tools_v5/commit_gate.py"
V6 = HERE / "commit_gate.py"
FENCE = chr(96)*3
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def run(path, args, key, root=ROOT):
    result = subprocess.run([sys.executable, "-B", str(path), *map(str, args)],
                            env={**os.environ, "T5_ROOT": str(root), "PYTHONIOENCODING":"utf-8"},
                            encoding="utf-8", stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    with (REC / (key + ".txt")).open("x", encoding="utf-8") as f:
        f.write(result.stdout)
    return result.returncode, result.stdout
def flags(output):
    m = re.search(r"(?ms)^flags: (\d+)\n(.*?)^RESULT: (PASS|REFUSE)$", output)
    if not m:
        raise AssertionError("missing gate verdict: " + output[-250:])
    val = m[2].splitlines()
    assert len(val) == int(m[1])
    return val
def eq(key, actual, expected):
    print(f"{key}: observed {actual!r} expected {expected!r}", flush=True)
    if actual != expected:
        raise AssertionError(key)
def write(dir_, name, data):
    dir_.mkdir(exist_ok=True, parents=True)
    file = dir_ / name
    with file.open("x", encoding="utf-8", newline="") as handle:
        handle.write(data)
    return file
def draft(body, claims=(), kind=None, action="none"):
    header = ["# Acceptance fixture", "Tier 3", "Action: "+action]
    if kind:
        header.append("Kind: "+kind)
    return "\n".join([*header, body, FENCE+"claims", *claims, FENCE, ""])
def checked_file(file):
    # Bound gates may open their own dependencies. Stop before running them if a claim
    # would reach a protected name outside the legacy gate's own pre-open rejection.
    data = file.read_text(encoding="utf-8")
    for line in data.splitlines():
        fields = [p.strip() for p in line.split("|")]
        if len(fields) < 3 or not re.fullmatch(r"C\d+", fields[0]):
            continue
        if fields[1] not in ("sha","exec","value","ruling","line","output","time","count"):
            continue
        path = fields[2].replace("\\","/")
        if re.search(r"judgement|(?:^|/)cl\d+s_|_s/", path, re.I):
            if not re.search(r"truth|真值|sealed|封存|confirmation", path, re.I):
                raise ValueError("protected legacy dependency in corpus; stop")
def gate(file, key, script=V6, root=ROOT):
    checked_file(file)
    code, raw = run(script, [file], key, root)
    return code, flags(raw)
DISPATCH = ROOT/"cl958_dispatch_reviewer_tools_v6/DISPATCH_CL958_REVIEWER_TOOLS_V6_r2.md"
BOUND = {m[1]: ROOT/m[2] for m in re.finditer(r"(?m)^(C\d+) \| (?:sha|exec) \| T5\\([^|]+?) \| [a-f0-9]{64}$", DISPATCH.read_text(encoding="utf-8"))}
def claims_add(text, *claims):
    return text.replace(FENCE+"claims\n", FENCE+"claims\n"+"\n".join(claims)+"\n", 1)
def rel(path):
    return "T5\\" + str(path.relative_to(ROOT)).replace("/", "\\")
