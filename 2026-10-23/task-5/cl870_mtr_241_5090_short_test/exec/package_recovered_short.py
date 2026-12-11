import base64
import difflib
import hashlib
import json
from pathlib import Path


root = Path(__file__).resolve().parent
binding = json.loads((root / "frozen.json").read_bytes())


def text(name):
    file = root / name
    raw = file.read_bytes()
    if hashlib.sha256(raw).hexdigest() != binding["run_files"][name]:
        raise ValueError(f"Frozen input differs: {name}")
    return raw.decode("utf-8")


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected one host-path expression: {old}")
    return source.replace(old, new)


run = text("run_241.py")
revised_run = replace_once(run, "out = ROOT / mode", 'out = ROOT / "recovery_short" / mode')
supervisor = text("supervisor.py")
revised_supervisor = replace_once(supervisor, '"run_241.py", mode', '"run_241_recovered_short.py", mode')
revised_supervisor = replace_once(revised_supervisor, '["operator", "compute", "supply"]', '["operator", "compute"]')
revised_supervisor = replace_once(revised_supervisor, '("operator", "compute", "supply")', '("operator", "compute")')
revised_supervisor = replace_once(revised_supervisor, 'if gpu["name"] == "NVIDIA GeForce RTX 5090"',
                                  'if gpu["index"] == 0 and gpu["name"] == "NVIDIA GeForce RTX 5090"')
files = {"run_241_recovered_short.py": revised_run, "supervise_recovered_short.py": revised_supervisor}
proof = {}
for name, content in files.items():
    compile(content, name, "exec")
    raw = content.encode("utf-8")
    with (root/name).open("xb") as out:
        out.write(raw)
    proof[name] = (base64.b64encode(raw).decode("ascii"), hashlib.sha256(raw).hexdigest())
with (root/"recovered_short.diff").open("x", encoding="utf-8", newline="\n") as out:
    out.writelines(difflib.unified_diff(run.splitlines(True), revised_run.splitlines(True), "run_241.py",
                                      "run_241_recovered_short.py"))
    out.writelines(difflib.unified_diff(supervisor.splitlines(True), revised_supervisor.splitlines(True),
                                      "supervisor.py", "supervise_recovered_short.py"))
request = f"""set -euo pipefail
umask 077
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
cd /home/thsxw/cl870_mtr_5090_short
python3 -I -S -B - <<'CL870'
import hashlib, base64
from pathlib import Path
assert Path('supply/result.json').is_file()
root = Path('recovery_short')
root.mkdir(mode=0o700)
for name, (encoded, expected) in {proof!r}.items():
    data = base64.b64decode(encoded)
    assert hashlib.sha256(data).hexdigest() == expected
    with Path(name).open('xb') as out:
        out.write(data)
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest() == expected
with (root/'console.txt').open('x'):
    pass
CL870
nice -n 19 python3 -I -B supervise_recovered_short.py 2>&1 | tee --output-error=warn -a recovery_short/console.txt
"""
with (root/"recovered_short_request.sh").open("x", encoding="utf-8", newline="\n") as out:
    out.write(request)
print(json.dumps({name: values[1] for name, values in proof.items()}, sort_keys=True))
