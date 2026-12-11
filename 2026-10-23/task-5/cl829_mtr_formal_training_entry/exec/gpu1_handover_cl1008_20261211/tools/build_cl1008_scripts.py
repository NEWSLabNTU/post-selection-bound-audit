"""Build the CL1008 party A remote scripts from the local tool files (base64 payloads; digests embedded).
usage: python -B build_cl1008_scripts.py   (refuses to overwrite any existing output)
outputs in ../remote: deploy_cl1008_01.sh, read_rehearsal_r13_01.sh, arm_waiter_cl1008.sh, read_waiter_cl1008.sh
"""
import base64
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
REMOTE = os.path.join(BASE, 'remote')
LAUNCH = os.path.join(BASE, '..', 'label_free_throughput_20261206', 'nuplan', 'derived_r4', 'launch_tp_a1.sh')
LAUNCH_SHA = '26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff'
W = '/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008'
R = '/tmp3/thsxw_mtr_formal/throughput06_20261206'
UUID = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'


def rd(p):
    return open(p, 'rb').read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def b64(b):
    s = base64.b64encode(b).decode()
    return '\n'.join(s[i:i + 76] for i in range(0, len(s), 76))


files = {
    'waiter_tp_cl1008.py': rd(os.path.join(HERE, 'waiter_tp_cl1008.py')),
    'launch_tp_a1.sh': rd(LAUNCH),
    'rehearsal_cl1008.sh': rd(os.path.join(HERE, 'rehearsal_cl1008.sh')),
}
if sha(files['launch_tp_a1.sh']) != LAUNCH_SHA:
    sys.exit('launch_tp_a1.sh digest %s != %s' % (sha(files['launch_tp_a1.sh']), LAUNCH_SHA))

deploy = ['nvidia-smi', 'set -eu', 'W=%s' % W, 'date +%Y-%m-%dT%H:%M:%S%:z', 'test ! -e "$W"', 'mkdir -m 700 "$W"']
for name, data in files.items():
    deploy += ["base64 -d > \"$W/%s\" <<'B64'" % name, b64(data), 'B64']
deploy += ['cd "$W"', "sha256sum -c <<'SUMS'"] + ['%s  %s' % (sha(d), n) for n, d in files.items()] + ['SUMS']
deploy += ['set +e', 'bash "$W/rehearsal_cl1008.sh"', 'echo "REHEARSAL_RC $?"', 'echo DEPLOY_REHEARSAL_DONE']

summ = open(os.path.join(HERE, 'rehearsal_cl1008.sh'), encoding='utf-8').read()
start = summ.index('summ() {')
end = summ.index('\nPY\n}', start) + len('\nPY\n}')
read13 = ['nvidia-smi', 'set -u', 'W=%s' % W, 'PY="/usr/bin/python3 -I -S -B"', 'RH=$W/rehearsal_01',
          'date +%Y-%m-%dT%H:%M:%S%:z',
          summ[start:end], 'summ R13_detached', 'cut -c1-400 "$RH/R13_detached/state/waiter.log"',
          'cat "$RH/R13_detached/state/stdout.txt" | cut -c1-200 | tail -3', 'echo READ_R13_DONE']

arm = ['nvidia-smi', 'set -eu', 'W=%s' % W, 'R=%s' % R, 'date +%Y-%m-%dT%H:%M:%S%:z', 'cd "$W"',
       "sha256sum -c <<'SUMS'", '%s  waiter_tp_cl1008.py' % sha(files['waiter_tp_cl1008.py']),
       '%s  launch_tp_a1.sh' % LAUNCH_SHA, 'SUMS',
       'test ! -e "$W/state/called"', 'test ! -e "$R/launch_a1"', 'test ! -e "$R/run_a1"', 'mkdir -p "$W/state"',
       'cd /home/thsxw',
       'setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_tp_cl1008.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &',
       'echo "WAITER_PID $!"', 'sleep 5', 'cut -c1-1500 "$W/state/waiter.log"', 'echo ARM_DONE']

readw = ['nvidia-smi', 'set -u', 'W=%s' % W, 'R=%s' % R, 'L=$R/launch_a1', 'date +%Y-%m-%dT%H:%M:%S%:z',
         'echo "== waiter state"', 'ls -la "$W/state"', 'cut -c1-2000 "$W/state/waiter.log" | tail -n 25',
         'cat "$W/state/called" 2>&1', 'tail -c 3000 "$W/state/launch.stdout" 2>&1', 'tail -c 1500 "$W/state/launch.stderr" 2>&1',
         'echo "== launch_a1"', 'ls -la "$L" 2>&1',
         'for f in t_start_unix t_exit_unix t_release_unix t_readback_end_unix tp.rc CHAIN_DONE.json; do echo "$f: $(cat "$L/$f" 2>&1)"; done',
         'tail -n 20 "$L/chain.log" 2>&1', 'tail -c 2000 "$L/tp.stderr" 2>&1', 'cat "$L/release_apps.csv" 2>&1',
         'echo "== run_a1"', 'ls -la "$R/run_a1" 2>&1', 'head -c 4000 "$R/run_a1/SUMMARY.json" 2>&1; echo',
         'echo "== GPU1 now"', 'nvidia-smi -i %s --query-compute-apps=pid,used_memory --format=csv' % UUID,
         'echo READ_WAITER_DONE']

os.makedirs(REMOTE, exist_ok=True)
for name, lines in (('deploy_cl1008_01.sh', deploy), ('read_rehearsal_r13_01.sh', read13),
                    ('arm_waiter_cl1008.sh', arm), ('read_waiter_cl1008.sh', readw)):
    p = os.path.join(REMOTE, name)
    if os.path.exists(p):
        sys.exit('refuse to overwrite ' + p)
    data = ('\n'.join(lines) + '\n').encode()
    with open(p, 'wb') as f:
        f.write(data)
    print('%s  remote/%s' % (sha(data), name))
for n, d in files.items():
    print('%s  payload %s' % (sha(d), n))
