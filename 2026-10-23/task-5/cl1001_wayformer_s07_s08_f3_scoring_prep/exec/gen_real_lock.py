"""Real Delta_WF lock config and 241 scripts (release DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md f0ad1470, section 1.2
and 2). Runs on the PC after seed 08's real scoring reconciled. Seed 06: formal RECEIPT/ACTIONS/WINDOWS under the
destination of seed 06's real scoring request, receipt digest = PC copy 309dacb5..., status passed, formal_sha256 from
that request. Seeds 07/08: the same three files under the destinations of their signed scoring requests, receipt
digests from their reconciled collects, status passed. Refuses on any mismatch.
Writes records/delta_wf_lock_real_01_prep/ (REAL_CONFIG.json, lock_real_241.sh, read_real_241.sh); never overwrites.
usage: python -B gen_real_lock.py"""
import base64
import hashlib
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
fsha = lambda p: sha(Path(p).read_bytes())
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
LOCK = '/home/thsxw/cl1001_delta_wf_lock_01'
CODE_SHA = '0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e'
assert fsha(TASK / 'exec/delta_wf_lock.py') == CODE_SHA
assert fsha(TASK / 'DISPATCH_DELTA_WF_LOCK_REAL_RUN_20261207.md') == 'f0ad147007a7a32167adedb6b429aefad141ab82c11d958f534feb30454af7b2'

seeds = []
d06 = T5 / 'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/records/real_score_06_01'
req06 = json.loads((d06 / 'request.json').read_bytes())
rec06 = json.loads((d06 / 'primary/formal/RECEIPT.json').read_bytes())
assert fsha(d06 / 'primary/formal/RECEIPT.json') == '309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2'
assert rec06['status'] == 'passed' and rec06['ledger_sha256'] == req06['formal']['sha256'] == '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'
seeds.append((20261006, req06, fsha(d06 / 'primary/formal/RECEIPT.json')))
for seed in (20261007, 20261008):
    nn = str(seed)[-2:]
    d = TASK / f'records/real_score_s{nn}_01'
    req = json.loads((d / 'request.json').read_bytes())
    rec = json.loads((d / 'RECONCILED.json').read_bytes())
    receipt = json.loads((d / 'collected/primary/formal/RECEIPT.json').read_bytes())
    digest = rec['results']['primary/formal/RECEIPT.json']
    assert fsha(d / 'collected/primary/formal/RECEIPT.json') == digest and rec['results']['backup/formal/RECEIPT.json'] == digest
    assert receipt['status'] == 'passed' and receipt['ledger_sha256'] == req['formal']['sha256'] and req['seed'] == seed
    assert rec['events'][-1]['event'] == 'closed'
    seeds.append((seed, req, digest))

config = dict(aggregator=dict(path='/home/thsxw/cl131/cl149_gate/ego_scorer.py', sha256='2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
              seeds=[dict(seed=s, formal_sha256=r['formal']['sha256'],
                          receipt=dict(path=f"{r['destination']}/formal/RECEIPT.json", sha256=dg),
                          actions=f"{r['destination']}/formal/ACTIONS.jsonl", windows=f"{r['destination']}/formal/WINDOWS.jsonl")
                     for s, r, dg in seeds])
cfg_b = (json.dumps(config, indent=1) + '\n').encode('utf-8')
out = TASK / 'records/delta_wf_lock_real_01_prep'
out.mkdir()
with (out / 'REAL_CONFIG.json').open('xb') as f:
    f.write(cfg_b)
C = sha(cfg_b)
RUN = f'{LOCK}/real_01'
receipts = ''.join(f"{e['receipt']['sha256']}  {e['receipt']['path']}\n" for e in config['seeds'])
lock = f'''set -eu
umask 077
date "+NOW %F %T"
nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
df -B1 --output=avail {LOCK} | tail -1
test ! -e {RUN} || {{ echo "STOP: {RUN} exists"; exit 5; }}
pgrep -u thsxw -f "scoring_entries.py|delta_wf_lock.py|p4_score|placebo" && {{ echo "STOP: another CL1001 process runs"; exit 6; }} || true
echo "{CODE_SHA}  {LOCK}/exec/delta_wf_lock.py" | sha256sum -c -
sha256sum -c - <<'SUMS'
{receipts}SUMS
mkdir -m 700 {RUN}
echo '{base64.b64encode(cfg_b).decode()}' | base64 -d > {RUN}/REAL_CONFIG.json
echo "{C}  {RUN}/REAL_CONFIG.json" | sha256sum -c -
cd {RUN}
export CUDA_VISIBLE_DEVICES=
date "+START lock %F %T"
setsid nohup bash -c 'nice -n 15 ionice -c2 -n7 {PY} -B {LOCK}/exec/delta_wf_lock.py REAL_CONFIG.json {C} {RUN}/DELTA_WF.json > {RUN}/lock.out 2>&1; echo $? > {RUN}/lock.rc' > /dev/null 2>&1 < /dev/null &
sleep 3
pgrep -u thsxw -af "delta_wf_lock.py" | grep -v pgrep || echo "NO_PROCESS_AFTER_3S"
ls -la {RUN}
echo LOCK_LAUNCH_END
'''
read = f'''set -u
date "+NOW %F %T"
pgrep -u thsxw -af "delta_wf_lock.py" | grep -v pgrep || echo "NO_LOCK_PROCESS"
ls -la --time-style=full-iso {RUN}
echo "== lock.rc"; cat {RUN}/lock.rc 2>/dev/null || echo "NO_RC"
echo "== lock.out"; cat {RUN}/lock.out 2>/dev/null || echo "NO_LOCK_OUT"
if [ -e {RUN}/DELTA_WF.json ]; then echo "== DELTA_WF.json"; cat {RUN}/DELTA_WF.json; echo; sha256sum {RUN}/DELTA_WF.json; else echo "NO_JSON"; fi
sha256sum {LOCK}/exec/delta_wf_lock.py {RUN}/REAL_CONFIG.json
echo READ_END
'''
for n, s in (('lock_real_241.sh', lock), ('read_real_241.sh', read)):
    with (out / n).open('x', encoding='utf-8', newline='\n') as f:
        f.write(s)
for p in sorted(out.iterdir()):
    print(p.name, fsha(p))
print('CONFIG_SHA256', C)
