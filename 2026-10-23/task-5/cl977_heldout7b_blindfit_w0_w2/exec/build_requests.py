"""Build the exact SSH-wrapper request files from frozen and task-local bytes."""
import base64
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
DEPLOY = T5 / 'cl449_heldout_blind_fit_entry/deploy'
CODE = '/home/thsxw/cl131/cl449_blindfit/code_v5'
BASE = '/home/thsxw/cl131/cl977_w1'
RUN = f'{BASE}/s20261006'
LAUNCH = 'CL977_W1_s20261006'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PREAMBLE = f'''nvidia-smi
free -g
set -eu
umask 077
code={CODE}
base={BASE}
run={RUN}
launch={LAUNCH}
py={PY}
'''


def embedded(path, dest):
    data = base64.encodebytes(path.read_bytes()).decode('ascii')
    return f"base64 -d > \"{dest}\" <<'PAYLOAD'\n{data}PAYLOAD\n"


def write(name, script):
    (HERE / name).write_bytes(script.encode('utf-8'))


def main():
    gate = T5 / 'cl468_cl449_v5_freeze/GATE_CL449_V5_CODE_FREEZE.md'
    gate_line = gate.read_text(encoding='utf-8').splitlines()[5]
    code_sha, = re.findall(r'[a-f0-9]{64}', gate_line)
    spec = T5 / 'cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md'
    spec_line = spec.read_text(encoding='utf-8').splitlines()[111]
    reg = re.search(r'Stage 2 registration file SHA `([a-f0-9]{64})`', spec_line)[1]
    write('w0_start_w1.sh', PREAMBLE + '''test -x "$py"
test ! -e "$code"
mkdir "$base"
mkdir "$base/w0" "$run"
cd "$base/w0"
''' + embedded(DEPLOY / 'deploy_cl449_v5.tar', 'deploy.tar')
          + embedded(DEPLOY / 'SHA256SUMS_deploy_v5.txt', 'SHA256SUMS_deploy_v5.txt') + f'''
sha256sum -c <<'EXPECTED'
52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b  deploy.tar
31888eb570594bf376841b730183bf4846e6bf98f2c1b1770fcd5a822e9e6565  SHA256SUMS_deploy_v5.txt
EXPECTED
test "$(wc -l < SHA256SUMS_deploy_v5.txt)" -eq 48
mkdir -p "$code"
nice -n 19 tar -xf deploy.tar -C "$code"
(cd "$code" && nice -n 19 sha256sum -c "$base/w0/SHA256SUMS_deploy_v5.txt")
nice -n 19 "$py" -I -B - "$code" {code_sha} "$base/w0/SHA256SUMS_deploy_v5.txt" <<'PYTHON'
import hashlib
from pathlib import Path
import sys

code, expected, sums = sys.argv[1:]
sys.path.insert(0, code)
from cl449 import codefiles

digest, table = codefiles.manifest(code)
assert digest == expected
print('P1_PASS files=48 executable_files=%d manifest=%s' % (len(table), digest))
expected_file, name = Path(sums).read_text().splitlines()[0].split()
raw = (Path(code) / name).read_bytes()
copy = bytearray(raw)
copy[0] ^= 1
assert hashlib.sha256(raw).hexdigest() == expected_file
assert hashlib.sha256(copy).hexdigest() != expected_file
print('P1_FAIL_CASE=REFUSED', name)
PYTHON
r1=/home/thsxw/cl131/cl965_apply_entry/r1/s20261006/public/CL965_R1_s20261006/RECEIPT.json
prior=/home/thsxw/cl131/cl965_apply_entry/stage1_r2/input/handoff_20261006.bin
nice -n 19 "$py" -I -B - "$r1" "$prior" <<'PYTHON'
import hashlib
import json
from pathlib import Path
import sys

receipt, artifact = map(Path, sys.argv[1:])
record = json.loads(receipt.read_bytes())
assert (record['status'], record['system'], record['h5_sha256']) == ('SUCCESS', 20261006, None)
assert hashlib.sha256(artifact.read_bytes()).hexdigest() == record['handoff_sha256']
print('P3_REFERENCE_MATCH', record['handoff_sha256'])
PYTHON
df -h /home
pgrep -af '[n]vidia-cuda-mps-server' || test "$?" -eq 1
nvidia-smi pmon -c 1
''' + embedded(HERE / 'sample_w1.py', '$base/sample_w1.py') + '''
nice -n 19 "$py" -I -B "$code/tests/make_binding.py" "$code" 20261006 "$run/binding.json" standin A 1 10800 1800 28800
nohup setsid nice -n 19 "$py" -I -B "$base/sample_w1.py" "$code" "$run" "$launch" </dev/null >"$run/sampler.log" 2>&1 &
for attempt in $(seq 1 20); do
    test ! -f "$run/SAMPLER_READY" || break
    sleep 0.5
done
test -f "$run/SAMPLER_READY"
bash "$code/launch/blindfit_launch.sh" "$code" "$run/binding.json" "$run" "$launch" 20261006
''')
    write('w2.sh', PREAMBLE + embedded(HERE / 'precheck_w2.py', '$base/precheck_w2.py') + f'''
nice -n 19 "$py" -I -B "$base/precheck_w2.py" "$code" /home/thsxw/cl131/cl449_blindfit/bindings {reg}
''')
    write('collect_w1.sh', PREAMBLE + '''
receipt="$run/public/$launch/RECEIPT.json"
cat "$receipt"
cat "$run/sampler.log"
if test -f "$run/worker.json"; then cat "$run/worker.json"; fi
printf '\\nSAMPLES_BEGIN\\n'
cat "$run/samples.csv"
printf 'SAMPLES_END\\n'
''' + embedded(HERE / 'verify_w1.py', '$base/verify_w1.py') + '''
nice -n 19 "$py" -I -B "$base/verify_w1.py" "$code" "$run" "$launch"
''')


if __name__ == '__main__':
    main()
