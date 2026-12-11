r"""CL807 seed 07, dispatch 46d78c38 section 6, owner rulings 2026-12-07 (OWNER_RULINGS_S07_STEP6_20261207.txt 8df8ccb8):
build the seed-07 bindings and the unsigned release beside the derived code in records/s07_production_prep_r1, and generate
the upload batch and the one 142 plan check.

Inputs (each checked by digest or content):
- the five derived files in records/s07_production_prep_r1 (derive_s07_prep_code.py; digests printed here);
- seed 06's NAS copy receipt (0d68a41a), NAS binding (623a916e), MTR record-only binding (830217cd) and approved
  release (cb90f818);
- the MTR identity line, records/CL807_S07_MTR_IDENTITY_RAW.txt (read_s07_mtr_identity_142.sh on 142);
- the 07 gate package WAVE (8d718771) and manifest (1ce1ee30), dispatch 46d78c38, owner rulings 8df8ccb8, seed 06's
  continuation file 232c09b5, 08's DELIVERY (c3e934b6) and access_check (ef0e6940) PC copies.

Writes (exclusive; any existing output stops the build):
- records/s07_production_prep_r1/NAS_COPY_RECEIPT_S07.json: a byte copy of seed 06's receipt, which carries no seed
  or time (its keys are listed and checked);
- records/s07_production_prep_r1/NAS_INPUT_BINDING_S07_r1.json: seed 06's binding with seed 20261007 and the receipt
  path in s07_production_prep_r1, nothing else changed;
- records/s07_production_prep_r1/MTR_WATCH_BINDING_S07_RECORD_r1.json: seed 06's key set, filled from the 142 reading.
  The process must be the instance seed 06's binding names (pid, start ticks, command), because the producer digest is
  carried from that binding (the producer file lies outside the MTR READ path). The config digest is the process's
  own --config-sha256 argument and must equal seed 06's. The ruling source is dispatch 46d78c38 (section 6 item 3);
- records/s07_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json: seed 06's approved release keys
  with seed 07 values, status DRAFT_NOT_RELEASED, no approval record, plus a statements list;
- records/s07_production_prep_r1/PREP_SHA256.txt; records/upload_s07_prep_142.batch;
  records/plan_s07_prep_candidate_142.sh.

Stops: an input digest differs; MTR has ended (run_end_record) or is a different process instance (then nothing is
written: the derived entry needs a control binding, and "none" would need a code change outside the allowed ones).

usage: python -I -B build_s07_prep_materials.py
"""
from hashlib import sha256
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
T5 = TASK.parent
REC = TASK / 'records'
PREP = REC / 's07_production_prep_r1'
REMOTE = '/tmp3/thsxw_wf/cl807/s07_production_prep_r1'
GATES = '/tmp3/thsxw_wf/cl807/s07_gates_r1'
WAVE07 = '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'
MAN07 = '1ce1ee304235513843365f15d7d3ad060fa8969a1e9e15ce9c435b7d12720236'
INDEX = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
LOCAL_CACHE = '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive'
INPUTS = {
    'receipt06': (TASK / 'NAS_COPY_RECEIPT_S06.json', '0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671'),
    'nas06': (TASK / 'NAS_INPUT_BINDING_S06_r1.json', '623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485'),
    'mtr06': (TASK / 'MTR_WATCH_BINDING_S06_RECORD_r4.json', '830217cda859eca08658a62ab200aaa15c2701d384f15600ccb39e86e62b3c78'),
    'release06': (TASK / 'PRODUCTION_RELEASE_APPROVED_CL807_S06_NAS_r4.json', 'cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23'),
    'dispatch': (TASK / 'DISPATCH_CL807_S07_S08_GATES_20261206.md', '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'),
    'rulings': (REC / 'OWNER_RULINGS_S07_STEP6_20261207.txt', '8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309'),
    'continuation06': (TASK / 'CONTINUATION_S06_MIG_MEMORY_v5.json', '232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be'),
    'wave07': (REC / 'package_s07_gates_r1/WAVE.json', WAVE07),
    'manifest07': (REC / 'package_s07_gates_r1/BUNDLE_SHA256.txt', MAN07),
    'delivery08': (T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json',
                   'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'),
    'access08': (T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/access_check.json',
                 'ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694'),
}
CODE_FILES = ['run_cl807_production_nas_r4.py', 'cl807_nas_input_r1.py', 'cl807_mtr_record_r4.py',
              'run_cl807_resume_memory_v5.py', 'cl807_mig_memory_admission_v5.py']
MTR_RAW = REC / 'CL807_S07_MTR_IDENTITY_RAW.txt'
NAMES = dict(receipt='NAS_COPY_RECEIPT_S07.json', nas='NAS_INPUT_BINDING_S07_r1.json',
             mtr='MTR_WATCH_BINDING_S07_RECORD_r1.json', release='PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json')


def digest(raw):
    return sha256(raw).hexdigest()


def need(ok, message):
    if not ok:
        raise SystemExit('STOP ' + message)


def write_new(path, data):
    with path.open('xb') as handle:
        handle.write(data)
    return digest(data)


def main():
    raw = {}
    for key, (path, want) in INPUTS.items():
        raw[key] = path.read_bytes()
        need(digest(raw[key]) == want, f'input digest differs: {path}')
    code = {}
    for name in CODE_FILES:
        code[name] = digest((PREP / name).read_bytes())
    for name in list(NAMES.values()) + ['PREP_SHA256.txt']:
        need(not (PREP / name).exists(), f'output exists: {name}')
    for name in ('upload_s07_prep_142.batch', 'plan_s07_prep_candidate_142.sh'):
        need(not (REC / name).exists(), f'output exists: {name}')

    # NAS copy receipt: no seed or time inside, so seed 07's receipt is seed 06's bytes.
    receipt = json.loads(raw['receipt06'])
    need(sorted(receipt) == ['cache_path', 'files', 'index_sha256', 'mount', 'schema', 'source', 'total_bytes', 'windows'],
         'NAS receipt key set differs (a seed or time field would forbid a byte copy)')
    nas06 = json.loads(raw['nas06'])
    need(json.dumps(nas06, indent=2).encode() + b'\n' == raw['nas06'], 'seed 06 NAS binding serialization not reproduced')
    files = receipt['files']
    need((receipt['schema'], receipt['source'], receipt['cache_path'], receipt['mount'], receipt['index_sha256'],
          receipt['windows']) == ('cl807-nas-copy-v1', LOCAL_CACHE, nas06['cache_path'], nas06['mount'], INDEX, 2915),
         'NAS receipt content identity differs')
    need(len(files) == 2916 and len({r['name'] for r in files}) == 2916 and sum(r['bytes'] for r in files) == receipt['total_bytes']
         and {r['name']: r['sha256'] for r in files}.get('INDEX.json') == INDEX, 'NAS receipt inventory differs')
    wave = json.loads(raw['wave07'])
    need((wave['seed'], wave['scope'], wave['cache'], wave['code_manifest_sha256']) == (
        20261007, 'rehearsal', dict(path=LOCAL_CACHE, sha256=INDEX), MAN07), '07 WAVE identity differs')

    nas = dict(nas06)
    nas['seed'] = 20261007
    nas['copy_receipt_path'] = f'{REMOTE}/{NAMES["receipt"]}'
    changed = sorted(k for k in nas if nas[k] != nas06[k])
    need(changed == ['copy_receipt_path', 'seed'] and nas['copy_receipt_sha256'] == digest(raw['receipt06']), 'NAS binding change set differs')
    nas_raw = json.dumps(nas, indent=2).encode() + b'\n'

    # MTR record-only binding from the 142 reading.
    lines = [r for r in MTR_RAW.read_text(encoding='utf-8').splitlines() if r.startswith('CL807_S07_MTR_IDENTITY ')]
    need(len(lines) == 1, f'MTR identity lines: {len(lines)}')
    q = json.loads(lines[0].split(' ', 1)[1])
    mtr06 = json.loads(raw['mtr06'])
    need(json.dumps(mtr06, sort_keys=True, indent=2).encode() + b'\n' == raw['mtr06'], 'seed 06 MTR binding serialization not reproduced')
    need(q['run_end_record'] is False, 'MTR run_end_record exists: MTR has ended; write none and report')
    same = (q['pid'], q['pid_start_ticks'], q['command']) == (mtr06['pid'], mtr06['pid_start_ticks'], mtr06['command'])
    need(same, 'MTR process instance differs from seed 06 binding; producer digest cannot be carried; report')
    need((q['config_path'], q['config_sha256_argument'], q['producer'], q['gpu_uuid'], q['registered_comparison_sha256']) == (
        mtr06['config_path'], mtr06['config_sha256'], mtr06['producer'], mtr06['gpu_uuid'], mtr06['registered_comparison_sha256']),
        'MTR config, producer, GPU or comparison identity differs')
    need(q['window_rows'] == 60 and q['baseline']['rows'] == 60 and q['baseline_age_s'] <= 60, 'MTR baseline window differs')
    policy = mtr06['baseline_policy']
    need(policy.count('20261006') == 1, 'seed 06 baseline policy text differs')
    mtr = dict(at=q['at'], baseline=q['baseline'], baseline_age_s=q['baseline_age_s'], baseline_policy=policy.replace('20261006', '20261007'),
               cl807_seed=20261007, command=q['command'], config_path=q['config_path'], config_sha256=q['config_sha256_argument'],
               excess_action='record_only', gpu_uuid=q['gpu_uuid'], lineage_path=q['lineage_path'], output=q['output'],
               pid=q['pid'], pid_start_ticks=q['pid_start_ticks'], producer=q['producer'], producer_sha256=mtr06['producer_sha256'],
               registered_comparison_sha256=q['registered_comparison_sha256'], ruling_source_sha256=INPUTS['dispatch'][1],
               run_id=q['run_id'], run_start_identity=q['run_start_identity'], schema='cl807-mtr-training-watch-v1',
               timing_device=q['timing_device'], timing_inode=q['timing_inode'], timing_path=q['timing_path'])
    need(set(mtr) == set(mtr06), 'MTR binding key set differs from seed 06')
    mtr_raw = json.dumps(mtr, sort_keys=True, indent=2).encode() + b'\n'
    mtr_changed = sorted(k for k in mtr if mtr[k] != mtr06[k])

    # Unsigned release.
    rel06 = json.loads(raw['release06'])
    expected = [[m, a, v] for m, n in (('N1', 4), ('N1b', 4), ('N2', 2)) for a in range(n) for v in ('R', 'S')]
    need(rel06['shares'] == expected, 'seed 06 shares differ')
    delivery08, access08 = json.loads(raw['delivery08']), json.loads(raw['access08'])
    need((delivery08['seed'], access08['status'], access08['comparison']) == (20261008, 'settled', 'include'), '08 disposition differs')
    cont06 = json.loads(raw['continuation06'])
    statements = [
        f'Owner ledger ruling, dispatch 46d78c38 section 0 item 1: the seed-07 formal ledger (formal {wave["formal"]["sha256"]}, '
        'settled/include by the owner) counts as accepted by the reviewer under r4 section 2.3.',
        'r4 section 2.3 order, dispatch section 0 item 5: when the dispatch was written, seed 07 would start positive production '
        'before all three formal ledgers existed. Since then seed 08\'s disposition is done: DELIVERY '
        f'{INPUTS["delivery08"][1]} (seed 20261008) and access_check {INPUTS["access08"][1]} (settled/include), and seed 08\'s CPU '
        'gate ran on its formal ledger. This release records the order as the dispatch requires; the owner reads it at signing.',
        'Cross-seed coordination check, dispatch section 0 item 2: window sets, action identities and S0 input digests of all three '
        'seeds, after all three ledgers and before sealing. It is not part of this release.',
        f'MTR, dispatch section 6 item 3: mtr_excess_action record_only is proposed, as for seed 06; the owner decides by signing. '
        f'The training control binds MTR pid {q["pid"]} (start ticks {q["pid_start_ticks"]}), run {q["run_id"]}, as read at {q["at"]}. '
        'If that is not the live MTR process at parent start, the control module refuses and the binding is rebuilt.',
        f'Continuation form (i), owner ruling 8df8ccb8: run_cl807_resume_memory_v5.py derived for seed 07 '
        f'({code["run_cl807_resume_memory_v5.py"]}) and cl807_mig_memory_admission_v5.py unchanged '
        f'({code["cl807_mig_memory_admission_v5.py"]}) are staged beside the entry. A continuation file that binds them needs the '
        f'parent\'s MTR_BASELINE.json digest; it is written only after the parent starts and only under a separate owner '
        f'authorization, as seed 06\'s was ({INPUTS["continuation06"][1]}, minimum_free_bytes {cont06["minimum_free_bytes"]}).',
        f'NAS input: new seed-07 binding and copy receipt with seed 06\'s content identity (INDEX {INDEX}, 2915 windows, 2916 files); '
        'the receipt bytes equal seed 06\'s because the receipt carries no seed or time.',
        'No pre-emption, owner order change 2026-12-07 (supplement 02 item 5): if this release is signed before seed 08\'s GPU '
        'segment ends, seed 07 production takes the MIG after that segment ends.',
    ]
    release = dict(approval_record=None, approval_record_sha256=None, destination='/tmp3/thsxw_wf/cl807/production_s20261007_r1',
                   entry_sha256=code['run_cl807_production_nas_r4.py'], mtr_excess_action='record_only',
                   nas_input=dict(binding_path=f'{REMOTE}/{NAMES["nas"]}', binding_sha256=digest(nas_raw),
                                  module_sha256=code['cl807_nas_input_r1.py']),
                   run_name='production_s20261007_r1', schema='cl807-production-release-v1', scope='production', seed=20261007,
                   shares=expected, source_manifest_sha256=MAN07, source_wave_sha256=WAVE07, statements=statements,
                   status='DRAFT_NOT_RELEASED',
                   training_control=dict(binding_path=f'{REMOTE}/{NAMES["mtr"]}', binding_sha256=digest(mtr_raw),
                                         module_sha256=code['cl807_mtr_record_r4.py']))
    need(set(release) == set(rel06) | {'statements'}, 'release key set differs from seed 06 plus statements')
    release_raw = json.dumps(release, sort_keys=True, indent=2).encode() + b'\n'

    out = {NAMES['receipt']: raw['receipt06'], NAMES['nas']: nas_raw, NAMES['mtr']: mtr_raw, NAMES['release']: release_raw}
    sums = {}
    for name, data in out.items():
        sums[name] = write_new(PREP / name, data)
    sums.update(code)
    order = CODE_FILES + list(NAMES.values())
    listing = ''.join(f'{sums[n]}  {n}\n' for n in order).encode()
    prep_sha = write_new(PREP / 'PREP_SHA256.txt', listing)

    batch = f'mkdir {REMOTE}\n' + ''.join(f'put "{(PREP / n).as_posix()}" {REMOTE}/{n}\n' for n in order + ['PREP_SHA256.txt'])
    batch_sha = write_new(REC / 'upload_s07_prep_142.batch', batch.encode())
    checks = ''.join(f"  '{sums[n]}' \"$root/{n}\" \\\n" for n in order)
    script = PLAN_TEMPLATE.replace('@@CHECKS@@', checks).replace('@@PREP_SHA@@', prep_sha).replace(
        '@@RELEASE@@', NAMES['release']).replace('@@RELEASE_SHA@@', sums[NAMES['release']]).replace(
        '@@NAS@@', NAMES['nas']).replace('@@WAVE07@@', WAVE07).replace('@@MAN07@@', MAN07)
    need('@@' not in script, 'plan template placeholder left')
    plan_sha = write_new(REC / 'plan_s07_prep_candidate_142.sh', script.encode())

    for name in order:
        print('PREP_FILE', name, sums[name])
    print('PREP_FILE PREP_SHA256.txt', prep_sha)
    print('NAS_BINDING_CHANGED_KEYS', changed)
    print('MTR_BINDING_CHANGED_KEYS_VS_S06', mtr_changed)
    print('MTR_SAME_PROCESS_AS_S06', same, 'run_id_same_as_s06', q['run_id'] == mtr06['run_id'],
          'timing_same_as_s06', (q['timing_path'], q['timing_device'], q['timing_inode']) == (
              mtr06['timing_path'], mtr06['timing_device'], mtr06['timing_inode']))
    print('RELEASE', NAMES['release'], sums[NAMES['release']], 'status', release['status'], 'shares', len(release['shares']),
          'statements', len(statements))
    print('GENERATED upload_s07_prep_142.batch', batch_sha)
    print('GENERATED plan_s07_prep_candidate_142.sh', plan_sha)
    print('BUILD_RESULT PASS')


PLAN_TEMPLATE = r'''#!/usr/bin/env bash
# CL807 seed 07, step 6: the one non-forward plan check on 142 of the staged candidate (owner ruling 2026-12-07 item 2).
# Generated by build_s07_prep_materials.py. Writes only inside /tmp3/thsxw_wf/cl807/s07_production_prep_r1/plan_check_env;
# an audit hook refuses any other write-mode open, mkdir, rename, removal or link from Python, local history-cache reads
# and production-folder access; find lists files changed in /tmp3/thsxw_wf/cl807 and ~/.cache, ~/.config after the
# marker (s08_gates_r1, where seed 08's GPU segment writes, and plan_check_env are left out). Submits no production.
set -eu
root='/tmp3/thsxw_wf/cl807/s07_production_prep_r1'
production='/tmp3/thsxw_wf/cl807/production_s20261007_r1'
echo "=== date"; date -Iseconds
printf '%s  %s\n' \
@@CHECKS@@  '@@PREP_SHA@@' "$root/PREP_SHA256.txt" \
  '@@WAVE07@@' '/tmp3/thsxw_wf/cl807/s07_gates_r1/WAVE.json' \
  '@@MAN07@@' '/tmp3/thsxw_wf/cl807/s07_gates_r1/BUNDLE_SHA256.txt' | sha256sum -c
test ! -e "$production"
echo "=== production absent before: yes"
env_dir="$root/plan_check_env"
mkdir "$env_dir"
touch "$env_dir/MARKER"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$env_dir" TEMP="$env_dir" TMP="$env_dir" XDG_CACHE_HOME="$env_dir" MPLCONFIGDIR="$env_dir" TORCH_HOME="$env_dir"
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import json,os,runpy,sys
from pathlib import Path
root='/tmp3/thsxw_wf/cl807/s07_production_prep_r1'
env_dir=root+'/plan_check_env'
binding=json.loads(Path(root,'@@NAS@@').read_bytes())
cache=binding['cache_path']
local=binding['source_cache_path']
production='/tmp3/thsxw_wf/cl807/production_s20261007_r1'
WRITE=os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND
observed,writes=[],[]
def inside(path,base):
    return path==base or path.startswith(base+'/')
def full(value):
    return os.path.abspath(os.fsdecode(value))
def audit(event,args):
    if event=='open':
        if not isinstance(args[0],(str,bytes,os.PathLike)):return
        path=full(args[0])
        flags=args[2] if isinstance(args[2],int) else 0
        mode=args[1] if isinstance(args[1],str) else ''
        wants=bool(flags&WRITE) or any(c in mode for c in 'wax+')
        if inside(path,local):raise ValueError('plan attempted local history-cache read')
        if inside(path,production):raise ValueError('non-forward plan attempted production access')
        if path.startswith(cache+'/'):
            if wants:raise ValueError('plan attempted NAS input write')
            observed.append(dict(path=path,mode=args[1],flags=flags))
        if wants:
            if not inside(path,env_dir):raise ValueError('plan attempted write outside plan_check_env: '+path)
            writes.append(path)
    elif event in ('os.mkdir','os.remove','os.rmdir','os.symlink','os.link','os.rename','os.truncate','os.chmod','os.utime','os.chown','shutil.rmtree'):
        for value in args[:2]:
            if isinstance(value,(str,bytes,os.PathLike)):
                path=full(value)
                if not inside(path,env_dir):raise ValueError(event+' outside plan_check_env: '+path)
                writes.append(event+' '+path)
sys.addaudithook(audit)
sys.path.insert(0,root)
sys.argv=[root+'/run_cl807_production_nas_r4.py',root+'/@@RELEASE@@','@@RELEASE_SHA@@','plan']
runpy.run_path(sys.argv[0],run_name='__main__')
wave=json.loads(Path('/tmp3/thsxw_wf/cl807/s07_gates_r1/WAVE.json').read_bytes())
expected={cache+'/INDEX.json',*(cache+'/'+wid+'.npz' for wid in wave['windows'])}
if {r['path'] for r in observed}!=expected:raise ValueError('actual NAS read paths differ from plan')
print('CL807_S07_NAS_ACTUAL_READ_TRACE',json.dumps(observed,sort_keys=True))
print('CL807_S07_PLAN_WRITES_INSIDE_ENV',json.dumps(sorted(set(writes))))
print('CL807_S07_NAS_NON_FORWARD_PLAN_PASS',json.dumps(dict(actual_read_paths=len(expected),local_history_reads=0,NAS_writes=0,
    writes_outside_plan_check_env=0,production_submitted=False,admission_retried=False)))
PY
test ! -e "$production"
echo "=== production absent after: yes"
echo "=== changed after marker (cl807 without s08_gates_r1 and plan_check_env; ~/.cache; ~/.config)"
find /tmp3/thsxw_wf/cl807 \( -path /tmp3/thsxw_wf/cl807/s08_gates_r1 -o -path "$env_dir" \) -prune -o -newer "$env_dir/MARKER" -print || echo "=== find over cl807 returned non-zero"
find /home/thsxw/.cache /home/thsxw/.config -newer "$env_dir/MARKER" -print 2>/dev/null || true
echo "=== plan_check_env"; ls -la "$env_dir"
echo "=== prep folder"; ls -la "$root"
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
'''

if __name__ == '__main__':
    main()
