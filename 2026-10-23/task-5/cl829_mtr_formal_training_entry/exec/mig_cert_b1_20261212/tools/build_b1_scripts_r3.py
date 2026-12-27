"""Build the b1 remote scripts (base64 payloads, digests embedded).  usage: python -B build_b1_scripts.py
outputs in ../remote (refuses to overwrite): deploy_b1_01.sh, read_r13_b1_01.sh, arm_waiter_mig_b1.sh, read_mig_b1.sh
"""
import base64
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
B1 = os.path.dirname(HERE)
REMOTE = os.path.join(B1, 'remote')
R = '/tmp3/thsxw_mtr_formal/throughput06_20261206'
B, W = R + '/tree_b1_r3', R + '/waiter_mig_b1_r3'
GPU0 = 'GPU-d675772b-2b14-5155-8855-14786b425f58'


def rd(p):
    return open(p, 'rb').read()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def b64(b):
    s = base64.b64encode(b).decode()
    return '\n'.join(s[i:i + 76] for i in range(0, len(s), 76))


plan = json.loads(rd(os.path.join(B1, 'PLAN_MIG_B1_R3.json')))
build2 = dict(plan, purpose='rehearsal: real formal build on the CPU in two workers, GPUs hidden, no GPU phase',
              stages=[dict(plan['stages'][0], workers=[0, 1])])
tree = {'mig_cert_r3.py': rd(os.path.join(HERE, 'mig_cert_r3.py')), 'compare_mig_r3.py': rd(os.path.join(HERE, 'compare_mig_r3.py')),
        'PLAN_MIG_B1_R3.json': rd(os.path.join(B1, 'PLAN_MIG_B1_R3.json')), 'PLAN_BUILD2.json': (json.dumps(build2, indent=1) + '\n').encode()}
wait = {'waiter_mig_b1_r3.py': rd(os.path.join(HERE, 'waiter_mig_b1_r3.py')), 'launch_mig_b1_r3.sh': rd(os.path.join(HERE, 'launch_mig_b1_r3.sh')),
        'rehearsal_mig_b1_r3.sh': rd(os.path.join(HERE, 'rehearsal_mig_b1_r3.sh'))}
src = rd(os.path.join(HERE, 'waiter_mig_b1_r3.py')).decode()
if sha(wait['launch_mig_b1_r3.sh']) not in src:
    sys.exit('waiter does not carry the launch digest')
if sha(tree['PLAN_MIG_B1_R3.json']) not in wait['launch_mig_b1_r3.sh'].decode():
    sys.exit('launch script does not carry the plan digest')

put = []
for d, files in ((B, tree), (W, wait)):
    for name, data in files.items():
        put += ["base64 -d > '%s/%s' <<'B64'" % (d, name), b64(data), 'B64']
    put += ["(cd '%s' && sha256sum -c <<'SUMS'" % d] + ['%s  %s' % (sha(x), n) for n, x in files.items()] + ['SUMS', ')']

env = ('CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 '
       'PYTHONPATH=/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet HOME=$R/home TMPDIR=$R/tmp_b1 '
       'XDG_CACHE_HOME=$R/cache MPLCONFIGDIR=$R/cache TORCH_HOME=$R/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 '
       'MKL_NUM_THREADS=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=')
deploy = ['nvidia-smi', 'set -eu', 'R=%s' % R, 'B=%s' % B, 'W=%s' % W, 'date +%Y-%m-%dT%H:%M:%S%:z',
          'test ! -e "$B"', 'test ! -e "$W"', 'mkdir -m 700 "$B" "$W"', 'mkdir -p "$R/tmp_b1"'] + put
deploy += ['set +e', 'bash "$W/rehearsal_mig_b1_r3.sh"', 'echo "REHEARSAL_RC $?"',
           'echo "== real formal build on the CPU in two workers (GPUs hidden, no GPU phase)"',
           'CTRL=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006',
           'cd "$B"',
           'timeout 1800s env %s /home/thsxw/cl464/venv310/bin/python -B -u "$B/mig_cert_r3.py" supervise --mode real --build-only --seed 20261006 '
           '--plan "$B/PLAN_BUILD2.json" --plan-sha256 %s --r4-dir "$R/tree_4/label_free_entry/throughput" --input "$R/tree_4/input/INPUT.json" '
           '--input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e --out "$B/build2" '
           '--entry-dir /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry --formal-config "$CTRL/MTR_NUPLAN_S20261006_NAS_A0002.json" '
           '--formal-config-sha256 844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24 '
           '--lineage /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl --epoch 40 --require-epochs 40 '
           '> "$B/build2.stdout" 2> "$B/build2.stderr"' % (env, sha(tree['PLAN_BUILD2.json'])),
           'echo "BUILD2_RC $?"', 'cut -c1-900 "$B/build2.stdout"', 'tail -c 600 "$B/build2.stderr"',
           'for f in "$B"/build2/worker_*.err; do echo "$f $(stat -c %s "$f")"; done',
           'echo "== a1 reference shards load and compare with themselves"',
           "env CUDA_VISIBLE_DEVICES= /home/thsxw/cl464/venv310/bin/python -B - \"$B\" \"$R\" <<'PY'",
           'import json, sys',
           'sys.path.insert(0, sys.argv[1])',
           'import compare_mig_r3 as c',
           'R = sys.argv[2] + "/run_a1"',
           'for tag, p, want in (("formal", R + "/formal/w/88e74499ad7fecb66bb18c84_formal_r0000.npz", "d527b1aeb9a6d852e1fdb0e6d02b7ea2e9294e52302de6b4f3cb9e2e3e2a2e71"),',
           '                     ("certificate", R + "/certificate/w/88e74499ad7fecb66bb18c84_certificate_r0000.npz", "2459b29c9474be2671eb25bff1ad0eb33b4cfb1297d99b013bb1af2aacb0811b")):',
           '    d = c.ref_rows(c.load(p))',
           '    r = c.compare(tag, d, d)',
           '    print("REFSELF", tag, c.sha(p) == want, json.dumps(r, sort_keys=True))',
           'f = c.ref_rows(c.load(R + "/formal/w/88e74499ad7fecb66bb18c84_formal_r0000.npz"))',
           'g = c.ref_rows(c.load(R + "/certificate/w/88e74499ad7fecb66bb18c84_certificate_r0000.npz"))',
           'print("REFKEYS_EQUAL", all((f[k] == g[k]).all() for k in ("a_type", "o_slot", "i_index", "tensor_sha256")))',
           'PY',
           'echo "REFSELF_RC $?"',
           'echo "== the launch script refuses while the MIG is busy"',
           'A=$(nvidia-smi -i %s --query-compute-apps=pid --format=csv,noheader)' % GPU0,
           'if [ -n "$A" ]; then bash "$W/launch_mig_b1_r3.sh" > "$W/refusal.out" 2>&1; echo "REFUSAL_RC $? GPU0_APPS [$A]"; '
           'grep -v "^|\\|^+" "$W/refusal.out" | tail -4; if [ ! -e "$R/launch_b1" ]; then echo LAUNCH_B1_ABSENT; fi; '
           'else echo "REFUSAL_SKIPPED GPU0 idle"; fi',
           'echo DEPLOY_B1_DONE']

reh = wait['rehearsal_mig_b1_r3.sh'].decode()
s = reh.index('summ() {')
e = reh.index('\nPY\n}', s) + len('\nPY\n}')
read13 = ['nvidia-smi', 'set -u', 'W=%s' % W, 'PY="/usr/bin/python3 -I -S -B"', 'RH=$W/rehearsal_01', 'date +%Y-%m-%dT%H:%M:%S%:z',
          reh[s:e], 'summ R13_detached', 'echo READ_R13_DONE']
arm = ['nvidia-smi', 'set -eu', 'R=%s' % R, 'W=%s' % W, 'B=%s' % B, 'date +%Y-%m-%dT%H:%M:%S%:z',
       "(cd \"$W\" && sha256sum -c <<'SUMS'", '%s  waiter_mig_b1_r3.py' % sha(wait['waiter_mig_b1_r3.py']),
       '%s  launch_mig_b1_r3.sh' % sha(wait['launch_mig_b1_r3.sh']), 'SUMS', ')',
       "(cd \"$B\" && sha256sum -c <<'SUMS'"] + ['%s  %s' % (sha(x), n) for n, x in tree.items()] + ['SUMS', ')',
       'O2=$R/waiter_mig_b1_r2/launch_mig_b1_r2.sh',
       'if [ "$(sha256sum "$O2" | cut -d" " -f1)" = 2439072aed56a5278d24eda0afeb7a5577c26cc159cc4bf01672709dc9d931b5 ]; then '
       'echo "# disabled by b1 r3 (supplement CL1017-19 section 1): the r2 waiter refuses on the digest" >> "$O2"; fi',
       'echo "R2_LAUNCH_COPY $(sha256sum "$O2" | cut -d" " -f1)"', 'pgrep -af waiter_mig_b1_r2 | cut -c1-160',
       'test ! -e "$W/state/called"', 'test ! -e "$R/launch_b1"', 'test ! -e "$R/run_b1"', 'mkdir -p "$W/state"', 'cd /home/thsxw',
       'setsid nohup /usr/bin/python3 -I -S -B "$W/waiter_mig_b1_r3.py" --mode real > "$W/state/stdout.txt" 2>&1 < /dev/null &',
       'echo "WAITER_PID $!"', 'sleep 5', 'cut -c1-1500 "$W/state/waiter.log"', 'echo ARM_DONE']
readb = ['nvidia-smi', 'set -u', 'R=%s' % R, 'W=%s' % W, 'L=$R/launch_b1', 'O=$R/run_b1', 'date +%Y-%m-%dT%H:%M:%S%:z',
         'echo "== waiter"', 'tail -n 3 "$W/state/waiter.log" 2>&1 | cut -c1-600', 'pgrep -af waiter_mig_b1_r3 | cut -c1-160',
         'echo "== launch_b1"', 'ls -la "$L" 2>&1', 'for f in t_start_unix t_exit_unix t_release_unix t_compare_end_unix sup.rc CHAIN_DONE.json; do echo "$f: $(cat "$L/$f" 2>&1)"; done',
         'cat "$L/chain.log" 2>&1', 'cat "$O/EVENTS.jsonl" 2>&1', 'tail -c 1500 "$L/sup.stderr" 2>&1',
         'cat "$L/release_gpu.csv" "$L/release_apps.csv" 2>&1', 'for f in "$O"/worker_*.err; do test -s "$f" && { echo "== $f"; tail -c 600 "$f"; }; done 2>/dev/null',
         'echo "== compare"', 'cat "$L/compare.stdout" 2>&1', 'tail -c 800 "$L/compare.stderr" 2>&1',
         'echo "== SUMMARY_MIG.json"', 'cat "$O/SUMMARY_MIG.json" 2>&1; echo', 'sha256sum "$O/SUMMARY_MIG.json" "$O/COMPARE.json" 2>&1',
         'echo "== GPU0 now"', 'nvidia-smi -i %s --query-compute-apps=pid,used_memory --format=csv' % GPU0, 'echo READ_MIG_B1_DONE']

os.makedirs(REMOTE, exist_ok=True)
for name, lines in (('deploy_b1_r3_01.sh', deploy), ('read_r13_b1_r3_01.sh', read13), ('arm_waiter_mig_b1_r3.sh', arm), ('read_mig_b1_r3.sh', readb)):
    p = os.path.join(REMOTE, name)
    if os.path.exists(p):
        sys.exit('refuse to overwrite ' + p)
    data = ('\n'.join(lines) + '\n').encode()
    with open(p, 'wb') as fh:
        fh.write(data)
    print('%s  remote/%s' % (sha(data), name))
for d, files in (('tree_b1_r3', tree), ('waiter_mig_b1_r3', wait)):
    for n, x in files.items():
        print('%s  %s/%s' % (sha(x), d, n))
