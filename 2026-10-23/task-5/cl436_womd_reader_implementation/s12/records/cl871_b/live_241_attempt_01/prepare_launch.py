"""Reproduce the release's launch block with a pinned, exclusive install preamble."""
import base64
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
RELEASE = T5 / 'cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md'
SCRIPT = HERE.parent / 'count_tie_exposure.py'
RELEASE_PIN = '9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce'
PIN = '8b3354a40875589c37403d31f643de54a295f5ad3feb5b53d26cd48ab4d0c936'


def bound(path, wanted):
    body = path.read_bytes()
    observed = hashlib.sha256(body).hexdigest()
    print(f'{path.name} observed={observed} expected={wanted}')
    if observed != wanted:
        raise ValueError('input digest mismatch')
    return body


release = bound(RELEASE, RELEASE_PIN)
script = bound(SCRIPT, PIN)
block = release.decode().replace('\r\n', '\n').split('```bash\n', 1)[1].split('\n```', 1)[0]
prefix = """nvidia-smi || exit $?
set -eu
PIN='@PIN@'
job=/home/thsxw/cl436_womd_reader/cl871_b
script="$job/count_tie_exposure.py"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
parent=/home/thsxw/cl436_womd_reader
test -x "$py"
test -d "$parent"
test ! -L "$parent"
test -O "$parent"
test "$(realpath -e -- "$parent")" = "$parent"
test -w "$parent"
test ! -L "$job"
if test -e "$job"; then
  test -d "$job"
  test -O "$job"
  test -w "$job"
fi
test ! -e "$job/attempt_01"
test ! -L "$job/attempt_01"
printf 'PREFLIGHT output_attempt=absent owner=%s\n' "$(id -un)"
for ledger in /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006 /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007 /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008; do
  test -d "$ledger"
  test -r "$ledger"
  test -x "$ledger"
  test "$(realpath -e -- "$ledger")" = "$ledger"
  mount=$(findmnt -n -o TARGET -T "$ledger")
  test "$mount" = /mnt/evo
  printf 'PREFLIGHT ledger=%s mount=%s\n' "${ledger##*/}" "$mount"
done
printf 'PREFLIGHT output_mount=%s\n' "$(findmnt -n -o TARGET -T "$parent")"
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c2 -n7 "$py" -B -c 'import sys, numpy; print("PREFLIGHT interpreter=%s numpy=%s" % (sys.executable, numpy.__version__))'
umask 077
if test ! -e "$job"; then
  mkdir "$job"
fi
test ! -L "$script"
if test -e "$script"; then
  test -f "$script"
  test -O "$script"
  printf '%s  %s\n' "$PIN" "$script" | sha256sum -c -
  printf 'INSTALL reused_exact_bytes\n'
else
  printf '%s' '@B64@' | "$py" -B -c '
import base64, hashlib, sys
data = base64.b64decode(sys.stdin.buffer.read(), validate=True)
if hashlib.sha256(data).hexdigest() != sys.argv[2]:
    sys.exit("transfer digest mismatch")
with open(sys.argv[1], "xb") as stream:
    stream.write(data)
' "$script" "$PIN"
  printf '%s  %s\n' "$PIN" "$script" | sha256sum -c -
  printf 'INSTALL created_exact_bytes\n'
fi
"""
payload = prefix.replace('@PIN@', PIN).replace('@B64@', base64.b64encode(script).decode())
payload += block + '\nprintf "LAUNCH_PID %s\\n" "$(cat "$job/attempt_01/launch.pid")"\n'
target = HERE / 'launch_241.sh'
with target.open('xb') as f:
    f.write(payload.encode())
print('Approved launch block copied verbatim after line-ending normalization.')
