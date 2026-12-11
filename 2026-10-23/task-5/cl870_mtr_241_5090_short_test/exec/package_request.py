import argparse
import base64
import hashlib
from pathlib import Path


here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("mode", choices=("build", "run"))
args = parser.parse_args()


def bundle(filename):
    path = here / filename
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    print(filename, digest, flush=True)
    return base64.b64encode(raw).decode("ascii"), digest


if args.mode == "build":
    code, digest = bundle("build_241.py")
    request = f"""set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
python3 -I -B - <<'CL870'
import base64, hashlib
payload = base64.b64decode({code!r})
assert hashlib.sha256(payload).hexdigest() == {digest!r}
exec(compile(payload, 'build_241.py', 'exec'))
CL870
"""
else:
    names = ("operator_fixture.py", "run_241.py", "supervisor.py", "ACCEPTANCE_PLAN.md", "frozen.json")
    files = {name: bundle(name) for name in names}
    request = f"""set -euo pipefail
umask 077
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=''
cd /home/thsxw/cl870_mtr_5090_short
python3 -I -B - <<'CL870'
import base64, hashlib
from pathlib import Path
for path, (encoded, expected) in {files!r}.items():
    payload = base64.b64decode(encoded)
    assert hashlib.sha256(payload).hexdigest() == expected
    with Path(path).open('xb') as out:
        out.write(payload)
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest() == expected
CL870
exec nice -n 19 python3 -I -B supervisor.py
"""
with (here / f"{args.mode}_request.sh").open("x", encoding="utf-8", newline="\n") as out:
    out.write(request)
