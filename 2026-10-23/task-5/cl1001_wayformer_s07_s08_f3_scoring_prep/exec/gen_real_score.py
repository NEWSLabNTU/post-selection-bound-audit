"""CL1001 real registered scoring (purpose scoring) transaction files for one seed, after its real F3 receipt passed
and its F3 log transaction reconciled (records/real_f3_sNN_01/RECONCILED.json). Mirrors seed 06's real_score_06_01
(dedicated log copy, signed unlock, request, release fields, collect of receipts only) with the bwrap view of the
owner ruling of 2026-12-07 (the three disposition copies mapped read-only to their /tmp3 paths, nothing else
remapped), the P4-tested driver form (disposition check before and after, /tmp3 absent on the host), and a detached
launch with its own exit file.
The final request differs from the signed draft only in the F3 receipt reference and the release fields (asserted).
usage: python -B gen_real_score.py SEED          (writes records/real_score_sNN_01/, never overwrites)"""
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
SIG = {20261007: ('p5_s07/UNSIGNED_CL1001_S07_F3_AND_SCORING_r3.md', 'a3784ab9c848fbc63fa7a4012299146b948cff9ad286ad8c7b416a004f361476', 'continuation_20261206_01'),
       20261008: ('p5_s08/UNSIGNED_CL1001_S08_F3_AND_SCORING_r2.md', '8bd24bc49423a625a8a8a4ac1dcdc69db7fd899b3dd8a00c47b3bee14cc61367', 'continuation_20261206_02')}[seed]
ROOT = f'/home/thsxw/cl812_s{nn}_rehearsal_01'
RUN = f'{ROOT}/real_score_{nn}_01'
E = f'{ROOT}/cl1001_exec'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PLAN = '405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e'
REG = '/home/thsxw/cl812_s06_production_01/wayformer_plan_v1_0.md'
CONT = f'/tmp3/thsxw_wf/cl788/full02_20261130_r6/{SIG[2]}'
PCLOG = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
SESSION = 'Claude Code session d2f1cb2c-0490-4785-83fd-1d4df127b423 (CL1001 executor)'
sha = lambda b: hashlib.sha256(b).hexdigest()
fsha = lambda p: sha(Path(p).read_bytes())
dump = lambda o: (json.dumps(o, indent=2) + '\n').encode('utf-8')

f3dir = TASK / f'records/real_f3_s{nn}_01'
rec = json.loads((f3dir / 'RECONCILED.json').read_bytes())
f3 = json.loads((f3dir / 'primary/F3.json').read_bytes())
assert f3['passed'] is True and f3['purpose'] == 'minimum_usability_gate', 'F3 receipt has not passed'
assert rec['events'][-1]['event'] == 'closed' and rec['results']['primary/F3.json'] == fsha(f3dir / 'primary/F3.json')
assert fsha(PCLOG) == rec['reconciled_sha256'], 'PC log moved since the F3 reconciliation'
f3_unlock = json.loads((f3dir / 'request.json').read_bytes())['unlocks']['minimum_usability_gate']
f3_ref = dict(path=f'{ROOT}/real_f3_{nn}_01/primary/F3.json', sha256=fsha(f3dir / 'primary/F3.json'))

out = TASK / f'records/real_score_s{nn}_01'
out.mkdir()
sig_doc, sig_rec = TASK / SIG[0], TASK / 'records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt'
assert fsha(sig_doc) == SIG[1]
gate = TASK / 'GATE_CL1001_P5_S07_R3_S08_R2_20261207.md'
assert fsha(gate) == 'bd6260c10e4271714bcf23452f4762de98eba677cbdada119d064ddfec7abb74'
now = datetime.now().astimezone().isoformat()

draft_u = json.loads((TASK / f'p5_s{nn}/scoring.unlock.DRAFT.json').read_bytes())
unlock = dict(draft_u)
unlock.update(registration_path=REG, phrase=f'DEV-UNBLIND:scoring:{PLAN}', draft=False, owner='Yiming',
              signature_source=f'Owner signature relayed in chat 2026-12-07 on {SIG[0]} {SIG[1]} (F3 section and scoring section), '
                               f'record records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt {fsha(sig_rec)}; scoring after F3 receipt '
                               f'{f3_ref["sha256"]} passed and the F3 log reconciled to {rec["reconciled_sha256"]}',
              recorded_at=now)
assert draft_u['seed'] == seed and draft_u['purpose'] == 'scoring' and draft_u['registration_sha256'] == PLAN
assert {k for k in unlock if unlock[k] != draft_u.get(k)} == {'registration_path', 'phrase', 'draft', 'owner', 'signature_source', 'recorded_at'}
unlock_b = dump(unlock)

draft_r = json.loads((TASK / f'p5_s{nn}/SCORING_REQUEST_DRAFT.json').read_bytes())
req = json.loads(json.dumps(draft_r))
req.update(run_root=RUN, destination=f'{RUN}/primary', backup=f'{RUN}/backup', log=f'{RUN}/ACCESS_LOG.md')
req['unlocks'] = dict(minimum_usability_gate=f3_unlock, scoring=dict(path=f'{RUN}/signed_unlock.json', sha256=sha(unlock_b)))
req['receipts'] = dict(draft_r['receipts'], F3=f3_ref)
changed = {k for k in req if req[k] != draft_r.get(k)}
assert changed == {'run_root', 'destination', 'backup', 'log', 'unlocks', 'receipts'} and set(req) == set(draft_r), changed
assert {k for k in req['receipts'] if req['receipts'][k] != draft_r['receipts'][k]} == {'F3'} and draft_r['receipts']['F3'] is None
assert draft_r['unlocks'] == {'minimum_usability_gate': None, 'scoring': None}
assert req['decision']['path'] == f'{CONT}/decision.json'
req_b = dump(req)

base = PCLOG.read_bytes()
fields = dict(seed=seed, host='10.4.42.241', purpose='scoring', signed_sheet=SIG[1], sheet_path=SIG[0],
              signature_record=dict(path='records/OWNER_SIGNATURE_P5_S07_R3_S08_R2_20261207.txt', sha256=fsha(sig_rec)),
              gate=dict(path=gate.name, sha256=fsha(gate)), request_draft=fsha(TASK / f'p5_s{nn}/SCORING_REQUEST_DRAFT.json'),
              unlock=dict(path=f'{RUN}/signed_unlock.json', sha256=sha(unlock_b)), request=dict(path=f'{RUN}/request.json', sha256=sha(req_b)),
              f3=f3_ref, f3_reconciled=dict(path=f'records/real_f3_s{nn}_01/RECONCILED.json', sha256=fsha(f3dir / 'RECONCILED.json')),
              formal=req['formal'], certificate=req['certificate'], decision=req['decision'], primary=f'{RUN}/primary', backup=f'{RUN}/backup',
              exclusive_from=now, exclusive_until='PC log reconciliation', log_custodian=SESSION, sole_launcher=SESSION,
              pc_log='T5/cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md', base_sha256=sha(base), base_bytes=len(base), log_copy=f'{RUN}/ACCESS_LOG.md',
              view='bwrap: --tmpfs /, every top-level entry at its own path (/proc --bind, /dev --dev-bind, symlinks recreated), '
                   'three --ro-bind of pair_01/disposition/{decision,investigation,owner}.json to ' + CONT,
              launch='detached: setsid nohup driver.sh, scoring exit code in score.rc, driver end in DRIVER_DONE')
fields_b = dump(fields)

disp = json.loads((TASK / f'records/DISP_EXPECT_s{nn}_r3.json').read_bytes())
disp_sha = fsha(TASK / f'records/DISP_EXPECT_s{nn}_r3.json')
driver = f'''#!/bin/bash
set -u
RUN={RUN}
LOG=$RUN/SCORE.log
PY={PY}
fin() {{ echo "DRIVER_DONE $1 $(date '+%F %T')" >> $LOG; exit 0; }}
cd {E}
export PYTHONPATH={ROOT}/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "START disposition_before $(date '+%F %T')" >> $LOG
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s{nn}_r3.json {disp_sha} before > $RUN/disposition_before.out 2>&1
grep -q "^RESULT disposition before PASS$" $RUN/disposition_before.out || fin "STOP disposition_before"
args=(--tmpfs /)
for d in /*; do
  case "$d" in
    /proc) args+=(--bind /proc /proc);;
    /dev) args+=(--dev-bind /dev /dev);;
    *) if [ -L "$d" ]; then args+=(--symlink "$(readlink "$d")" "$d"); else args+=(--bind "$d" "$d"); fi;;
  esac
done
args+=(--ro-bind {ROOT}/pair_01/disposition/decision.json {CONT}/decision.json --ro-bind {ROOT}/pair_01/disposition/investigation.json {CONT}/investigation.json --ro-bind {ROOT}/pair_01/disposition/owner.json {CONT}/owner.json)
cmd=(bwrap "${{args[@]}}" "$PY" -B {ROOT}/score_mask_01/scoring_entries.py score $RUN/request.json {sha(req_b)})
printf '%q ' "${{cmd[@]}}" > $RUN/BWRAP_CMD.txt; echo >> $RUN/BWRAP_CMD.txt
echo "BWRAP_VERSION $(bwrap --version)" >> $LOG
cd {ROOT}/score_mask_01
echo "START score_bwrap $(date '+%F %T')" >> $LOG
"${{cmd[@]}}" > $RUN/score.out 2>&1; rc=$?
echo $rc > $RUN/score.rc
echo "END score_bwrap rc=$rc $(date '+%F %T')" >> $LOG
cd {E}
"$PY" -Bu check_disposition_241.py DISP_EXPECT_s{nn}_r3.json {disp_sha} after > $RUN/disposition_after.out 2>&1
grep -q "^RESULT disposition after PASS$" $RUN/disposition_after.out || fin "STOP disposition_after"
test ! -e /tmp3 && echo "TMP3_ABSENT" >> $LOG || echo "TMP3_PRESENT" >> $LOG
fin "rc=$rc"
'''
driver_b = driver.encode('utf-8')
files = {'ACCESS_LOG.md': base, 'signed_unlock.json': unlock_b, 'request.json': req_b, 'release_fields.json': fields_b, 'driver.sh': driver_b}
for n, b in (('log.base.md', base), ('signed_unlock.json', unlock_b), ('request.json', req_b), ('release_fields.json', fields_b), ('driver.sh', driver_b)):
    with (out / n).open('xb') as f:
        f.write(b)

man = json.loads((TASK / f'records/bundle_s{nn}/candidate_01/candidate_manifest.json').read_bytes())
pins = [(REG, PLAN), (f3_unlock['path'], f3_unlock['sha256']), (f3_ref['path'], f3_ref['sha256']),
        (f'{ROOT}/real_f3_{nn}_01/backup/F3.json', f3_ref['sha256']),
        (req['a1']['path'], req['a1']['sha256']), (req['groups']['path'], req['groups']['sha256']), (req['f3_inputs']['path'], req['f3_inputs']['sha256']),
        (req['receipts']['RANK']['path'], req['receipts']['RANK']['sha256']), (req['receipts']['B10']['path'], req['receipts']['B10']['sha256']),
        (req['receipts']['disposition']['path'], req['receipts']['disposition']['sha256']), (req['packing']['path'], req['packing']['sha256']),
        (f"{req['certificate']['path']}/INDEX.json", req['certificate']['sha256']),
        (f'{E}/check_disposition_241.py', fsha(TASK / 'exec/check_disposition_241.py')), (f'{E}/DISP_EXPECT_s{nn}_r3.json', disp_sha)]
pins += [(f'{ROOT}/pair_01/disposition/{k}', v) for k, v in disp['files'].items()]
pins += [(f'{ROOT}/candidate_01/{rel}', d) for rel, d in sorted(man.items())]
sums = ''.join(f'{d}  {p}\n' for p, d in pins)

pre = f'''set -u
date "+NOW %F %T"
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
df -B1 --output=avail /home | tail -1
du -sb {ROOT}/pair_01/run/score.primary {ROOT}/pair_01/run/score.backup
test ! -e {RUN} && echo "RUN_ROOT_ABSENT {RUN}" || echo "STOP: run root exists"
test ! -e /tmp3 && echo "HOST_TMP3_ABSENT" || echo "STOP: /tmp3 exists on the host"
pgrep -u thsxw -af "scoring_entries.py|delta_wf_lock.py|p4_score|placebo" | grep -v pgrep && echo "STOP: other scoring process" || echo "NO_OTHER_SCORING_PROCESS"
bwrap --version
sha256sum -c --quiet - <<'SUMS' && echo "PINS_OK {len(pins)}" || echo "STOP: pin digest differs"
{sums}SUMS
ls {ROOT}/score_mask_01 >/dev/null && sha256sum {ROOT}/score_mask_01/*.py | sort -k2
echo PRELAUNCH_END
'''
blob = lambda b: base64.b64encode(zlib.compress(b, 9)).decode()
stage = ['set -eu', 'umask 077', 'date "+NOW %F %T"', 'nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader',
         'df -B1 --output=avail /home | tail -1', f'test ! -e {RUN} || {{ echo "STOP: run root exists"; exit 5; }}',
         'pgrep -u thsxw -f "scoring_entries.py" && { echo "STOP: other scoring_entries process"; exit 6; } || true',
         f'mkdir -m 700 {RUN}', "/usr/bin/python3 - <<'PY'", 'import base64, zlib, hashlib', 'from pathlib import Path', f'd = Path({RUN!r})']
for n, b in files.items():
    stage += [f'p = d / {n!r}', 'assert not p.exists()', f'p.write_bytes(zlib.decompress(base64.b64decode({blob(b)!r})))',
              f'assert hashlib.sha256(p.read_bytes()).hexdigest() == {sha(b)!r}, {n!r}']
stage += ['print("STAGED", sorted(x.name for x in d.iterdir()))', 'PY', f'sha256sum {RUN}/*', 'date "+LAUNCH %F %T"',
          f'setsid nohup bash {RUN}/driver.sh > {RUN}/driver.out 2>&1 < /dev/null &', 'sleep 5',
          'pgrep -u thsxw -af "driver.sh|scoring_entries.py score|check_disposition" | grep -v pgrep || echo "NO_PROCESS_AFTER_5S"',
          f'cat {RUN}/SCORE.log 2>/dev/null; ls -la {RUN}', 'echo STAGE_LAUNCH_END']
stage_s = '\n'.join(stage) + '\n'

status = f'''set -u
date "+NOW %F %T"
pgrep -u thsxw -af "driver.sh|scoring_entries.py score|check_disposition" | grep -v pgrep || echo "NO_SCORING_PROCESS"
cat {RUN}/SCORE.log 2>/dev/null
ls -la --time-style=full-iso {RUN} {RUN}/primary 2>&1 | head -40
tail -c 600 {RUN}/ACCESS_LOG.md
echo STATUS_END
'''
collect = f'''set -eu
date "+NOW %F %T"
pgrep -u thsxw -af "driver.sh|scoring_entries.py score" | grep -v pgrep && {{ echo "STOP: driver still running"; exit 7; }} || echo "NO_SCORING_PROCESS"
cat {RUN}/SCORE.log; cat {RUN}/BWRAP_CMD.txt
/usr/bin/python3 - <<'PY'
from pathlib import Path
import base64, hashlib, json
r = Path({RUN!r})
sha = lambda b: hashlib.sha256(b).hexdigest()
b = (r / 'ACCESS_LOG.md').read_bytes()
split = {len(base)}
assert sha(b[:split]) == {sha(base)!r}, 'remote log prefix differs'
allowed = ['primary/ACCESS.json', 'primary/READ_COUNTS.json', 'primary/FORMAL_RADII_RECEIPT.json', 'primary/CERTIFICATE_RADII_RECEIPT.json',
           'primary/ORDER.jsonl', 'score.rc', 'score.out', 'SCORE.log', 'BWRAP_CMD.txt', 'disposition_before.out', 'disposition_after.out', 'driver.out']
for side in ('primary', 'backup'):
    for role in ('formal', 'certificate'):
        allowed.extend(side + '/' + role + '/' + f for f in ('RECEIPT.json', 'INVALID_WINDOWS.json'))
files = {{}}
for name in allowed:
    p = r / name
    if p.is_file():
        raw = p.read_bytes()
        files[name] = {{'sha256': sha(raw), 'bytes': base64.b64encode(raw).decode()}}
print('COLLECT_JSON ' + json.dumps({{'prefix_sha256': sha(b[:split]), 'log_sha256': sha(b), 'suffix': base64.b64encode(b[split:]).decode(), 'files': files,
      'failure_files': sorted(p.name for p in (r / 'primary').glob('*FAILURE*.json'))}}))
PY
echo COLLECT_END
'''
for n, s in ((f'prelaunch_s{nn}_241.sh', pre), (f'stage_launch_s{nn}_241.sh', stage_s), (f'status_s{nn}_241.sh', status), (f'collect_s{nn}_241.sh', collect)):
    with (out / n).open('x', encoding='utf-8', newline='\n') as f:
        f.write(s)
for p in sorted(out.iterdir()):
    print(p.name, fsha(p), p.stat().st_size)
print('base', sha(base), len(base), 'pins', len(pins))
