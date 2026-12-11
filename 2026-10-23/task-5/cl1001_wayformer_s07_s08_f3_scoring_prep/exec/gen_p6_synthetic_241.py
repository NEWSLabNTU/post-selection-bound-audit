"""CL1001 P6 synthetic run: write the 241 script that runs delta_wf_lock.py (0f2ec47c) once on the formal outputs of
seed 06's full paired rehearsal (dec05_pair_01) and of the 07 and 08 P4 rehearsals, plus one single-field refused case
(seed 08 receipt digest with its last hex digit changed: must stop, no output file). CPU, nice 15 / ionice -c2 -n7.
Writes only under /home/thsxw/cl1001_delta_wf_lock_01 (exec/ and a fresh run folder); refuses an existing run folder.
usage: python -B gen_p6_synthetic_241.py RECEIPT07_SHA RECEIPT08_SHA TAG
  -> records/P6_SYNTH_CONFIG_<TAG>.json, records/P6_SYNTH_REFUSE_CONFIG_<TAG>.json, records/p6_synth_<TAG>_241.sh"""
import base64
import hashlib
import json
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
REC = TASK / 'records'
r07, r08, tag = sys.argv[1], sys.argv[2], sys.argv[3]
SCRIPT = TASK / 'exec/delta_wf_lock.py'
body = SCRIPT.read_bytes()
assert hashlib.sha256(body).hexdigest() == '0f2ec47ce3b2768c03f7ff23df55b637e3ab1c0b1929e815c4cacb0472184e4e'
L = '/home/thsxw/cl1001_delta_wf_lock_01'
RUN = f'{L}/synthetic_{tag}'


def seed(s, root, run, formal, receipt):
    d = f'{root}/{run}/score.primary/formal'
    return dict(seed=s, formal_sha256=formal, receipt=dict(path=f'{d}/RECEIPT.json', sha256=receipt),
                actions=f'{d}/ACTIONS.jsonl', windows=f'{d}/WINDOWS.jsonl')


cfg = dict(aggregator=dict(path='/home/thsxw/cl131/cl149_gate/ego_scorer.py', sha256='2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'),
           seeds=[seed(20261006, '/home/thsxw/cl812_s06_rehearsal_01', 'dec05_pair_01/run', '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95',
                       '509b277baae16397d97e6a0c0080bc78a40f76b2706dd2e8743406c47fcfc544'),
                  seed(20261007, '/home/thsxw/cl812_s07_rehearsal_01', 'pair_01/run', 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59', r07),
                  seed(20261008, '/home/thsxw/cl812_s08_rehearsal_01', 'pair_01/run', '23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798', r08)])
bad = json.loads(json.dumps(cfg))
last = bad['seeds'][2]['receipt']['sha256'][-1]
bad['seeds'][2]['receipt']['sha256'] = bad['seeds'][2]['receipt']['sha256'][:-1] + ('0' if last != '0' else '1')
files = {}
for name, value in ((f'P6_SYNTH_CONFIG_{tag}.json', cfg), (f'P6_SYNTH_REFUSE_CONFIG_{tag}.json', bad)):
    raw = (json.dumps(value, indent=1) + '\n').encode()
    with (REC / name).open('xb') as f:
        f.write(raw)
    files[name] = raw
files['delta_wf_lock.py'] = body
sha = {k: hashlib.sha256(v).hexdigest() for k, v in files.items()}
good, refuse = f'P6_SYNTH_CONFIG_{tag}.json', f'P6_SYNTH_REFUSE_CONFIG_{tag}.json'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
lines = ['set -eu', 'umask 077', 'nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader', 'df -B1 --output=avail /home | tail -1',
         f'test ! -e {RUN} || {{ echo STOP: {RUN} exists; exit 5; }}',
         'pgrep -u thsxw -f "p4_fixture.py|p4_score_r2.py|check_seed_241.py|placebo_rehearsal.py" && { echo STOP: another CL1001 process runs; exit 6; } || true',
         f'mkdir -p {L}/exec', f'mkdir {RUN}']
for name, raw in files.items():
    dest = f'{L}/exec/{name}' if name == 'delta_wf_lock.py' else f'{RUN}/{name}'
    lines += [f'if [ -e {dest} ]; then echo "{sha[name]}  {dest}" | sha256sum -c -; else',
              f"base64 -d > {dest} <<'B64'", base64.b64encode(raw).decode(), 'B64', 'fi', f'echo "{sha[name]}  {dest}" | sha256sum -c -']
lines += [f'cd {RUN}', 'export CUDA_VISIBLE_DEVICES=',
          f'set +e; nice -n 15 ionice -c2 -n7 {PY} -B {L}/exec/delta_wf_lock.py {refuse} {sha[refuse]} {RUN}/REFUSED_OUT.json > refuse.out 2>&1; rc=$?; set -e',
          'echo "REFUSE_CASE rc=$rc"; tail -2 refuse.out', f'test ! -e {RUN}/REFUSED_OUT.json && echo "REFUSE_CASE no output file" || echo "REFUSE_CASE OUTPUT EXISTS"',
          f'date "+START lock %F %T"; set +e; nice -n 15 ionice -c2 -n7 {PY} -B {L}/exec/delta_wf_lock.py {good} {sha[good]} {RUN}/DELTA_WF_SYNTHETIC.json > lock.out 2>&1; echo "LOCK rc=$?"; set -e; date "+END lock %F %T"',
          'cat lock.out', f'cat {RUN}/DELTA_WF_SYNTHETIC.json', f'sha256sum {RUN}/DELTA_WF_SYNTHETIC.json']
out = REC / f'p6_synth_{tag}_241.sh'
with out.open('x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
for k, v in sha.items():
    print(k, v)
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest())
