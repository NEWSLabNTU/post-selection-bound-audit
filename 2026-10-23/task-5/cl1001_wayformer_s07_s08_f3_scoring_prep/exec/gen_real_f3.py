"""CL1001 real F3 (purpose minimum_usability_gate) transaction files for one seed, after the owner signed the seed's
P5 document (records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt). Mirrors seed 06's real_f3_06_01 transaction
(stage, launch, collect, reconcile) with three changes: the run root is new under this seed's root; the F3 process
is launched detached with its own exit file (f3.rc) so that an ssh client timeout cannot cut it; a read-only
prelaunch check on 241 runs first.
The final request differs from the signed draft only in the release fields (run_root, unlocks.minimum_usability_gate,
destination, backup, log); the signed unlock differs from its draft only in the filled fields and the signature
fields. Both are asserted here.
usage: python -B gen_real_f3.py SEED          (writes records/real_f3_sNN_01/, never overwrites)"""
import base64
import hashlib
import json
import sys
import zlib
from datetime import datetime
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
seed = int(sys.argv[1])
nn = str(seed)[-2:]
SIG = {20261007: ('p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r3.md', 'a3784ab9c848fbc63fa7a4012299146b948cff9ad286ad8c7b416a004f361476'),
       20261008: ('p5_s08/UNSIGNED_CL1001_S08_F3_AND_SCORING_r2.md', '8bd24bc49423a625a8a8a4ac1dcdc69db7fd899b3dd8a00c47b3bee14cc61367')}[seed]
ROOT = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
RUN = f'{ROOT}/real_f3_{nn}_01'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PLAN = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
REG = '/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md'
PCLOG = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
SESSION = 'Claude Code session d2f1cb2c-0490-4785-83fd-1d4df127b423 (CL1001 executor)'
SEVEN = {  # seed 06 real F3 release fields, same CL131 code root (gate C06)
    'cl131': ('/home/thsxw/cl131/formal_s20261007/code/cl131/__init__.py', '989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126'),
    'cl131.common': ('/home/thsxw/cl131/formal_s20261007/code/cl131/common.py', '26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa'),
    'cl131.ledger': ('/home/thsxw/cl131/formal_s20261007/code/cl131/ledger.py', '45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5'),
    'cl131.model_adapter': ('/home/thsxw/cl131/formal_s20261007/code/cl131/model_adapter.py', '24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb'),
    'cl131.native_rows': ('/home/thsxw/cl131/formal_s20261007/code/cl131/native_rows.py', 'a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa'),
    'cl131.scoring': ('/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py', '3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231'),
    'cl131.semantics': ('/home/thsxw/cl131/formal_s20261007/code/cl131/semantics.py', 'ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289')}
sha = lambda b: hashlib.sha256(b).hexdigest()
fsha = lambda p: sha(Path(p).read_bytes())
dump = lambda o: (json.dumps(o, indent=2) + '\n').encode('utf-8')

out = TASK / f'records/real_f3_s{nn}_01'
out.mkdir()
sig_doc = TASK / SIG[0]
assert fsha(sig_doc) == SIG[1], 'signed document digest differs'
sig_rec = TASK / 'records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt'
gate = TASK / 'GATE_CL1001_P5_S07_R3_S08_R2_20261207.md'
assert fsha(gate) == 'bd6260c10e4271714bcf23452f4762de98eba677cbdada119d064ddfec7abb74'
now = datetime.now().astimezone().isoformat()

# ---- signed unlock: draft + filled fields + signature fields, nothing else
draft_u = json.loads((TASK / f'p5_s{nn}/minimum_usability_gate.unlock.DRAFT.json').read_bytes())
unlock = dict(draft_u)
unlock.update(registration_path=REG, phrase=f'DEV-UNBLIND:minimum_usability_gate:{PLAN}', draft=False, owner='Yiming',
              signature_source=f'Owner signature relayed in chat 2026-12-07 on {SIG[0]} {SIG[1]} (F3 section and scoring section), '
                               f'record records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt {fsha(sig_rec)}',
              recorded_at=now)
assert draft_u['seed'] == seed and draft_u['purpose'] == 'minimum_usability_gate' and draft_u['registration_sha256'] == PLAN
assert {k for k in unlock if unlock[k] != draft_u.get(k)} == {'registration_path', 'phrase', 'draft', 'owner', 'signature_source', 'recorded_at'}
unlock_b = dump(unlock)

# ---- final request: draft + release fields, nothing else
draft_r = json.loads((TASK / f'p5_s{nn}/F3_REQUEST_DRAFT.json').read_bytes())
req = json.loads(json.dumps(draft_r))
req.update(run_root=RUN, destination=f'{RUN}/primary', backup=f'{RUN}/backup', log=f'{RUN}/ACCESS_LOG.md')
req['unlocks'] = dict(minimum_usability_gate=dict(path=f'{RUN}/signed_unlock.json', sha256=sha(unlock_b)))
changed = {k for k in req if req[k] != draft_r.get(k)}
assert changed == {'run_root', 'destination', 'backup', 'log', 'unlocks'} and set(req) == set(draft_r), changed
assert all(draft_r[k] is None for k in ('run_root', 'destination', 'backup', 'log')) and draft_r['unlocks'] == {'minimum_usability_gate': None}
req_b = dump(req)

# ---- PC log snapshot (base); the 241 copy starts from these bytes
base = PCLOG.read_bytes()
fields = dict(sheet=SIG[1], sheet_path=SIG[0], signature_record=dict(path='records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt', sha256=fsha(sig_rec)),
              gate=dict(path=gate.name, sha256=fsha(gate)), custodian=SESSION, sole_launcher='same custodian',
              exclusive_from=now, exclusive_until='PC log reconciliation', snapshot_sha256=sha(base), snapshot_bytes=len(base),
              remote_log=f'{RUN}/ACCESS_LOG.md', request=dict(path=f'{RUN}/request.json', sha256=sha(req_b)),
              unlock=dict(path=f'{RUN}/signed_unlock.json', sha256=sha(unlock_b)), primary=f'{RUN}/primary', backup=f'{RUN}/backup',
              seven={k: f'{k} {p} {d}' for k, (p, d) in SEVEN.items()}, formal=req['formal'], purpose='minimum_usability_gate',
              launch='detached: setsid nohup, exit code in f3.rc, stdout+stderr in f3.out')
fields_b = dump(fields)

files = {'ACCESS_LOG.md': base, 'signed_unlock.json': unlock_b, 'request.json': req_b, 'release_fields.json': fields_b}
for n, b in (('log.base.md', base), ('signed_unlock.json', unlock_b), ('request.json', req_b), ('release_fields.json', fields_b)):
    with (out / n).open('xb') as f:
        f.write(b)

man = json.loads((TASK / f'records/bundle_s{nn}/candidate_01/candidate_manifest.json').read_bytes())
man_sha = fsha(TASK / f'records/bundle_s{nn}/candidate_01/candidate_manifest.json')
pins = [(REG, PLAN), (req['a1']['path'], req['a1']['sha256']), (req['groups']['path'], req['groups']['sha256']),
        (req['f3_inputs']['path'], req['f3_inputs']['sha256']), (req['receipts']['RANK']['path'], req['receipts']['RANK']['sha256']),
        (req['receipts']['B10']['path'], req['receipts']['B10']['sha256']), (f'{ROOT}/candidate_01/candidate_manifest.json', man_sha)]
pins += [(f'{ROOT}/candidate_01/{rel}', d) for rel, d in sorted(man.items())] + list(SEVEN.values())
sums = ''.join(f'{d}  {p}\n' for p, d in pins)

# ---- prelaunch (read only)
pre = f'''set -u
date "+NOW %F %T"
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
hostname
df -B1 --output=avail /home | tail -1
test ! -e {RUN} && echo "RUN_ROOT_ABSENT {RUN}" || echo "STOP: run root exists"
pgrep -u thsxw -af "scoring_entries.py|delta_wf_lock.py|p4_score|placebo" | grep -v pgrep && echo "STOP: other scoring process" || echo "NO_OTHER_SCORING_PROCESS"
stat -c "H5 %n %s %Y" {req['h5_path']}
sha256sum -c --quiet - <<'SUMS' && echo "PINS_OK {len(pins)}" || echo "STOP: pin digest differs"
{sums}SUMS
cd {ROOT}/candidate_01
export PYTHONPATH="$PWD:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code" CUDA_VISIBLE_DEVICES=
{PY} -B - <<'PY'
import importlib, sys
from pathlib import Path
import scoring_entries
want = {json.dumps({k: p for k, (p, d) in SEVEN.items()})}
for n, p in want.items():
    got = str(Path(importlib.import_module(n).__file__).resolve())
    assert got == p, (n, got)
for mod, m in tuple(sys.modules.items()):
    f = getattr(m, '__file__', None)
    if f and (mod in ('registered_scores', 'scoring_entries', 'access_io', 'f3_inputs', 'packing_gate', 'preconditions') or mod.startswith('wfledger')):
        assert str(Path(f).resolve()).startswith('{ROOT}/candidate_01/'), (mod, f)
print('IMPORTS_OK', len(want))
PY
echo PRELAUNCH_END
'''

# ---- stage + detached launch
blob = lambda b: base64.b64encode(zlib.compress(b, 9)).decode()
stage = ['set -eu', 'umask 077', 'date "+NOW %F %T"', 'nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader',
         'df -B1 --output=avail /home | tail -1', f'test ! -e {RUN} || {{ echo "STOP: run root exists"; exit 5; }}',
         f'pgrep -u thsxw -f "scoring_entries.py" && {{ echo "STOP: other scoring_entries process"; exit 6; }} || true',
         f'mkdir -m 700 {RUN}', '/usr/bin/python3 - <<\'PY\'', 'import base64, zlib, hashlib', 'from pathlib import Path', f'd = Path({RUN!r})']
for n, b in files.items():
    stage += [f'p = d / {n!r}', 'assert not p.exists()', f'p.write_bytes(zlib.decompress(base64.b64decode({blob(b)!r})))',
              f'assert hashlib.sha256(p.read_bytes()).hexdigest() == {sha(b)!r}, {n!r}']
stage += ['print("STAGED", sorted(x.name for x in d.iterdir()))', 'PY',
          f'sha256sum {RUN}/ACCESS_LOG.md {RUN}/signed_unlock.json {RUN}/request.json {RUN}/release_fields.json',
          f'cd {ROOT}/candidate_01',
          f'export PYTHONPATH="$PWD:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"',
          'export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=',
          f'date "+LAUNCH %F %T"',
          f"setsid nohup bash -c '{PY} -B {ROOT}/candidate_01/scoring_entries.py f3 {RUN}/request.json {sha(req_b)} > {RUN}/f3.out 2>&1; echo $? > {RUN}/f3.rc' > /dev/null 2>&1 < /dev/null &",
          'sleep 3', 'pgrep -u thsxw -af "scoring_entries.py f3" | grep -v pgrep || echo "NO_PROCESS_AFTER_3S"', f'ls -la {RUN}', 'echo STAGE_LAUNCH_END']
stage_s = '\n'.join(stage) + '\n'

# ---- collect (read only)
collect = f'''set -eu
date "+NOW %F %T"
pgrep -u thsxw -af "scoring_entries.py f3" | grep -v pgrep || echo "NO_F3_PROCESS"
ls -la --time-style=full-iso {RUN} {RUN}/primary {RUN}/backup 2>&1 || true
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64, hashlib, json
d = Path({RUN!r})
sha = lambda b: hashlib.sha256(b).hexdigest()
b = (d / 'ACCESS_LOG.md').read_bytes()
split = {len(base)}
assert sha(b[:split]) == {sha(base)!r}, 'remote log prefix differs'
def record(n):
    p = d / n
    if not p.is_file():
        return None
    raw = p.read_bytes()
    return {{'sha256': sha(raw), 'bytes': base64.b64encode(raw).decode()}}
print('COLLECT_JSON ' + json.dumps({{'prefix_sha256': sha(b[:split]), 'log_sha256': sha(b), 'suffix': base64.b64encode(b[split:]).decode(),
      'files': {{n: record(n) for n in ['primary/F3.json', 'backup/F3.json', 'primary/ACCESS.json', 'primary/READ_COUNTS.json', 'f3.out', 'f3.rc']}}}}))
PY
echo COLLECT_END
'''
for n, s in ((f'prelaunch_s{nn}_241.sh', pre), (f'stage_launch_s{nn}_241.sh', stage_s), (f'collect_s{nn}_241.sh', collect)):
    with (out / n).open('x', encoding='utf-8', newline='\n') as f:
        f.write(s)
for p in sorted(out.iterdir()):
    print(p.name, fsha(p), p.stat().st_size)
print('snapshot', sha(base), len(base))
