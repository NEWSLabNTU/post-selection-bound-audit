r"""CL807 seed 08, dispatch 46d78c38 section 6, owner ruling 2026-12-07 (OWNER_RULINGS_S08_STEP6_20261207.txt 93c75970,
extending OWNER_RULINGS_S07_STEP6_20261207.txt 8df8ccb8 to seed 08): build the seed-08 bindings and the unsigned release
beside the derived code in records/s08_production_prep_r1, from seed 07's signed release r2, and generate the upload batch
and the one 142 plan check.

Inputs (each checked by digest or content):
- seed 07's signed r2 folder records/s07_production_prep_r2: PREP_SHA256.txt (6ec5c4fd) and the files it lists, the signed
  release (35c620da) with its approval record (31dbdd2b), and the unsigned r2 candidate (5569ad7d);
- the five derived files in records/s08_production_prep_r1 (derive_s08_prep_code.py), each of whose digests must appear in
  the AST output records/CHECK_S08_PREP_AST_OUTPUT.txt, which must end AST_TOTAL 13 UNEXPECTED 0 / AST_RESULT PASS;
- the MTR identity line, records/CL807_S08_MTR_IDENTITY_RAW.txt (read_s08_mtr_identity_142.sh on 142);
- the gate WAVEs of seeds 06, 07 and 08 (formal digests), the 08 manifest, dispatch 46d78c38, owner rulings 8df8ccb8,
  93c75970 and 11:03 (ce5e5bf9), supplement 03 (041beb1f), seed 06's continuation file (232c09b5), 08's DELIVERY
  (c3e934b6) and access_check (ef0e6940) PC copies, and the seed-07 r1 builder (8f3ed144) for its PLAN_TEMPLATE.

Writes (exclusive; any existing output stops the build):
- records/s08_production_prep_r1/NAS_COPY_RECEIPT_S08.json: a byte copy of seed 07's receipt (which is seed 06's bytes and
  carries no seed or time; its keys and content identity are checked);
- records/s08_production_prep_r1/NAS_INPUT_BINDING_S08_r1.json: seed 07's r2 binding with seed 20261008 and the receipt
  path in s08_production_prep_r1, nothing else changed;
- records/s08_production_prep_r1/MTR_WATCH_BINDING_S08_RECORD_r1.json: seed 07's binding with the new reading's time and
  baseline, cl807_seed 20261008 and the policy text's seed; the process, run, timing source, config, producer, GPU and
  comparison fields must equal seed 07's binding (the producer digest is carried from it; the producer file lies outside
  the MTR READ path);
- records/s08_production_prep_r1/PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json: seed 07's signed r2 keys with seed 08
  values, status DRAFT_NOT_RELEASED, no approval record, 8 statements;
- records/s08_production_prep_r1/PREP_SHA256.txt; records/upload_s08_prep_142.batch; records/plan_s08_prep_candidate_142.sh
  (the seed-07 r1 plan template with counted replacements; find leaves out seed 07 production's two write places).

Stops (nothing is written): an input digest differs; MTR has ended (run_end_record: the binding would be none, which the
derived entry cannot take without a code change outside the allowed ones; report to the owner); the MTR reading is not the
process instance and run of seed 07's binding (report).

usage: python -I -B build_s08_prep_materials.py
"""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

TASK = Path(__file__).resolve().parents[2]
T5 = TASK.parent
REC = TASK / 'records'
BASE = REC / 's07_production_prep_r2'
PREP = REC / 's08_production_prep_r1'
REMOTE = '/tmp3/thsxw_wf/cl807/s08_production_prep_r1'
WAVE08 = 'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16'
MAN08 = '0d5f7db357eeb641fc709a11b8d326bba4c1779d98ac7cdcf552df47d11b9afe'
INDEX = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
LOCAL_CACHE = '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive'
INPUTS = {
    'prep07': (BASE / 'PREP_SHA256.txt', '6ec5c4fdc27c29ffe57f5cf001be2baf348a005d61bf2be1c540e38a377e1349'),
    'approved07': (BASE / 'PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json', '35c620da1937faa031db288f9bfe3fde323bb6b91ba42b4ece241dcccb3955df'),
    'approval07': (BASE / 'APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt', '31dbdd2b4e6ebd57abdb38b8c3b3bc4277d63ba5c711c91f34ade79a85e08d5a'),
    'candidate07': (BASE / 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json', '5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308'),
    'wave06': (REC / 'package_scopefix_r2/WAVE.json', '46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c'),
    'wave07': (REC / 'package_s07_gates_r1/WAVE.json', '8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48'),
    'wave08': (REC / 'package_s08_gates_r1/WAVE.json', WAVE08),
    'manifest08': (REC / 'package_s08_gates_r1/BUNDLE_SHA256.txt', MAN08),
    'dispatch': (TASK / 'DISPATCH_CL807_S07_S08_GATES_20261206.md', '46d78c385a950abf81d114055b15cc48d886c1a3220bba20ba0c039fe7cd7c2b'),
    'rulings07': (REC / 'OWNER_RULINGS_S07_STEP6_20261207.txt', '8df8ccb8eeadd0015a3d162d2b7f3bac750f1c8e3cd34340889d797f1143c309'),
    'rulings08': (REC / 'OWNER_RULINGS_S08_STEP6_20261207.txt', '93c75970e5f6f7064baeb4baa7ff98de752e90186398428c83f085ac232f8418'),
    'rulings1103': (REC / 'OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt', 'ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8'),
    'supp03': (TASK / 'SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md', '041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4'),
    'continuation06': (TASK / 'CONTINUATION_S06_MIG_MEMORY_v5.json', '232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be'),
    'delivery08': (T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json',
                   'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'),
    'access08': (T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/access_check.json',
                 'ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694'),
    'builder07r1': (REC / 's07_prep_tools/build_s07_prep_materials.py', '8f3ed1443654bde3d15de846cd492ad6aea55f5131ee131da4079ad8e589fca4'),
    'ast': (REC / 'CHECK_S08_PREP_AST_OUTPUT.txt', None),
}
CODE_FILES = ['run_cl807_production_nas_r4.py', 'cl807_nas_input_r1.py', 'cl807_mtr_record_r4.py',
              'run_cl807_resume_memory_v5.py', 'cl807_mig_memory_admission_v5.py']
MTR_RAW = REC / 'CL807_S08_MTR_IDENTITY_RAW.txt'
NAMES = dict(receipt='NAS_COPY_RECEIPT_S08.json', nas='NAS_INPUT_BINDING_S08_r1.json',
             mtr='MTR_WATCH_BINDING_S08_RECORD_r1.json', release='PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json')
SAME_MTR = ['pid', 'pid_start_ticks', 'command', 'run_id', 'timing_path', 'timing_device', 'timing_inode', 'config_path',
            'producer', 'gpu_uuid', 'output', 'lineage_path', 'run_start_identity', 'registered_comparison_sha256']
PLAN_EDITS = [
    # (old, new, count) applied in order to the seed-07 r1 PLAN_TEMPLATE
    ('production_s20261007_r1', 'production_s20261008_r1', 2),
    ("(s08_gates_r1, where seed 08's GPU segment writes, and plan_check_env are left out)",
     "(production_s20261007_r1 and s07_production_prep_r2/production_exec_01, where seed 07 production writes, and "
     "plan_check_env are left out)", 1),
    ('\\( -path /tmp3/thsxw_wf/cl807/s08_gates_r1 -o -path "$env_dir" \\)',
     '\\( -path /tmp3/thsxw_wf/cl807/production_s20261007_r1 -o -path /tmp3/thsxw_wf/cl807/s07_production_prep_r2/production_exec_01 '
     '-o -path "$env_dir" \\)', 1),
    ('(cl807 without s08_gates_r1 and plan_check_env;',
     '(cl807 without production_s20261007_r1, s07_production_prep_r2/production_exec_01 and plan_check_env;', 1),
    ('CL807 seed 07, step 6', 'CL807 seed 08, step 6', 1),
    ('(owner ruling 2026-12-07 item 2)', '(owner ruling 93c75970, extending 8df8ccb8 item 2 to seed 08)', 1),
    ('s07_production_prep_r1', 's08_production_prep_r1', 3),
    ('build_s07_prep_materials.py', 'build_s08_prep_materials.py', 1),
    ('/tmp3/thsxw_wf/cl807/s07_gates_r1/', '/tmp3/thsxw_wf/cl807/s08_gates_r1/', 3),
    ('CL807_S07_', 'CL807_S08_', 3),
]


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
        need(want is None or digest(raw[key]) == want, f'input digest differs: {path}')
    ast_text = raw['ast'].decode('utf-8')
    need(ast_text.splitlines()[-2:] == ['AST_TOTAL 13 UNEXPECTED 0', 'AST_RESULT PASS'], 'AST output is not a pass')
    listed = dict(reversed(r.split('  ', 1)) for r in raw['prep07'].decode('utf-8').splitlines())
    base = {}
    for name, want in listed.items():
        base[name] = (BASE / name).read_bytes()
        need(digest(base[name]) == want, f'seed-07 r2 file differs from PREP_SHA256: {name}')
    need(sorted(p.name for p in PREP.iterdir()) == sorted(CODE_FILES), 'derived folder holds other than the five code files')
    code = {}
    for name in CODE_FILES:
        code[name] = digest((PREP / name).read_bytes())
        need(code[name] in ast_text, f'derived file digest not in the AST output: {name}')
    for name in ('upload_s08_prep_142.batch', 'plan_s08_prep_candidate_142.sh'):
        need(not (REC / name).exists(), f'output exists: {name}')

    # Signed seed-07 release r2: the unsigned candidate plus the owner's approval fields.
    rel7, cand7 = json.loads(raw['approved07']), json.loads(raw['candidate07'])
    need(json.dumps(rel7, sort_keys=True, indent=2).encode() + b'\n' == raw['approved07'], 'signed r2 serialization not reproduced')
    need(sorted(k for k in rel7 if rel7[k] != cand7.get(k)) == ['approval_record', 'approval_record_sha256', 'status']
         and set(rel7) == set(cand7), 'signed r2 differs from its candidate beyond the approval fields')
    need(rel7['status'] == 'approved' and rel7['approval_record_sha256'] == INPUTS['approval07'][1], 'seed-07 r2 approval differs')
    need(rel7['entry_sha256'] == listed['run_cl807_production_nas_r4.py'] and rel7['nas_input']['module_sha256'] ==
         listed['cl807_nas_input_r1.py'] and rel7['training_control']['module_sha256'] == listed['cl807_mtr_record_r4.py'],
         'signed r2 code digests differ from its folder')

    # NAS copy receipt: no seed or time inside, so seed 08's receipt is seed 07's (= seed 06's) bytes.
    receipt_raw = base['NAS_COPY_RECEIPT_S07.json']
    receipt = json.loads(receipt_raw)
    need(sorted(receipt) == ['cache_path', 'files', 'index_sha256', 'mount', 'schema', 'source', 'total_bytes', 'windows'],
         'NAS receipt key set differs (a seed or time field would forbid a byte copy)')
    nas7 = json.loads(base['NAS_INPUT_BINDING_S07_r2.json'])
    need(json.dumps(nas7, indent=2).encode() + b'\n' == base['NAS_INPUT_BINDING_S07_r2.json'], 'seed-07 NAS binding serialization not reproduced')
    files = receipt['files']
    need((receipt['schema'], receipt['source'], receipt['cache_path'], receipt['mount'], receipt['index_sha256'],
          receipt['windows']) == ('cl807-nas-copy-v1', LOCAL_CACHE, nas7['cache_path'], nas7['mount'], INDEX, 2915),
         'NAS receipt content identity differs')
    need(len(files) == 2916 and len({r['name'] for r in files}) == 2916 and sum(r['bytes'] for r in files) == receipt['total_bytes']
         and {r['name']: r['sha256'] for r in files}.get('INDEX.json') == INDEX, 'NAS receipt inventory differs')
    waves = {k: json.loads(raw[k]) for k in ('wave06', 'wave07', 'wave08')}
    wave = waves['wave08']
    need((wave['seed'], wave['scope'], wave['cache'], wave['code_manifest_sha256']) == (
        20261008, 'rehearsal', dict(path=LOCAL_CACHE, sha256=INDEX), MAN08), '08 WAVE identity differs')
    need([waves[k]['seed'] for k in ('wave06', 'wave07', 'wave08')] == [20261006, 20261007, 20261008], 'gate WAVE seeds differ')
    formal = {k: waves[k]['formal']['sha256'] for k in waves}

    nas = dict(nas7, seed=20261008, copy_receipt_path=f'{REMOTE}/{NAMES["receipt"]}')
    changed = sorted(k for k in nas if nas[k] != nas7[k])
    need(changed == ['copy_receipt_path', 'seed'] and nas['copy_receipt_sha256'] == digest(receipt_raw), 'NAS binding change set differs')
    nas_raw = json.dumps(nas, indent=2).encode() + b'\n'

    # MTR record-only binding: the same process instance and run as seed 07's binding, read again now.
    lines = [r for r in MTR_RAW.read_text(encoding='utf-8').splitlines() if r.startswith('CL807_S08_MTR_IDENTITY ')]
    need(len(lines) == 1, f'MTR identity lines: {len(lines)}')
    q = json.loads(lines[0].split(' ', 1)[1])
    mtr7 = json.loads(base['MTR_WATCH_BINDING_S07_RECORD_r1.json'])
    need(json.dumps(mtr7, sort_keys=True, indent=2).encode() + b'\n' == base['MTR_WATCH_BINDING_S07_RECORD_r1.json'],
         'seed-07 MTR binding serialization not reproduced')
    need(q['run_end_record'] is False, 'MTR run_end_record exists: MTR has ended; the binding would be none; report to the owner')
    q_cmp = dict(q, config_sha256=q['config_sha256_argument'])
    differ = [k for k in SAME_MTR + ['config_sha256'] if q_cmp.get(k) != mtr7.get(k)]
    need(not differ, f'MTR reading differs from seed 07 binding in {differ}: producer digest cannot be carried; report')
    need(q['window_rows'] == 60 and q['baseline']['rows'] == 60 and q['baseline_age_s'] <= 60, 'MTR baseline window differs')
    policy = mtr7['baseline_policy']
    need(policy.count('20261007') == 1, 'seed 07 baseline policy text differs')
    mtr = dict(mtr7, at=q['at'], baseline=q['baseline'], baseline_age_s=q['baseline_age_s'],
               baseline_policy=policy.replace('20261007', '20261008'), cl807_seed=20261008)
    mtr_changed = sorted(k for k in mtr if mtr[k] != mtr7[k])
    need(set(mtr) == set(mtr7) and set(mtr_changed) <= {'at', 'baseline', 'baseline_age_s', 'baseline_policy', 'cl807_seed'}
         and {'baseline_policy', 'cl807_seed'} <= set(mtr_changed), f'MTR binding change set differs: {mtr_changed}')
    mtr_raw = json.dumps(mtr, sort_keys=True, indent=2).encode() + b'\n'

    # Unsigned release from the signed seed-07 r2.
    expected = [[m, a, v] for m, n in (('N1', 4), ('N1b', 4), ('N2', 2)) for a in range(n) for v in ('R', 'S')]
    need(rel7['shares'] == expected and rel7['mtr_excess_action'] == 'record_only', 'seed 07 shares or MTR action differ')
    delivery08, access08 = json.loads(raw['delivery08']), json.loads(raw['access08'])
    need((delivery08['seed'], access08['status'], access08['comparison']) == (20261008, 'settled', 'include'), '08 disposition differs')
    dispatch = raw['dispatch'].decode('utf-8')
    need(dispatch.count('08 is treated the same once its disposition is done') == 1, 'dispatch section 0 item 1 text differs')
    cont06 = json.loads(raw['continuation06'])
    end_path = f'{mtr["output"]}/runs/{mtr["run_id"]}/run_end_record.json'
    i = {k: v[1] for k, v in INPUTS.items()}
    statements = [
        f'Owner ledger ruling, dispatch 46d78c38 section 0 item 1 ("08 is treated the same once its disposition is done"): the '
        f'seed-08 formal ledger (formal {formal["wave08"]}) counts as accepted by the reviewer under r4 section 2.3. Its disposition '
        f'is done: DELIVERY {i["delivery08"]} (seed 20261008) and access_check {i["access08"]} (settled/include).',
        'r4 section 2.3 order, dispatch section 0 item 5: all three formal ledgers existed before this release was built (gate WAVE '
        f'formal digests: seed 06 {formal["wave06"]}, seed 07 {formal["wave07"]}, seed 08 {formal["wave08"]}), and seed 08\'s CPU and '
        'GPU gates ran on its formal ledger. Seed 08 does not start positive production before all three exist, so there is no '
        'change of order to record.',
        'Cross-seed coordination check, dispatch section 0 item 2: window sets, action identities and S0 input digests of all three '
        'seeds, after all three ledgers and before sealing. It is not part of this release.',
        f'MTR, dispatch section 6 item 3 and owner ruling {i["rulings08"]} (extending {i["rulings07"]} to seed 08): '
        'mtr_excess_action record_only is proposed for seed 08, as signed for seeds 06 and 07; the owner decides by signing. '
        f'The training control binds MTR pid {mtr["pid"]} (start ticks {mtr["pid_start_ticks"]}), run {mtr["run_id"]}, as read at '
        f'{q["at"]}: the same process instance and run as seed 07\'s binding (read at {mtr7["at"]}). The control module is seed 07 '
        f'r2\'s, with the MTR end handling of supplement 03 ({i["supp03"]}) decision 1 as signed by the owner, changed in '
        f'seed-identity constants alone. Until that run\'s own end record {end_path} exists, every MTR check runs: if the bound '
        'process is not the live MTR process at parent start the control module refuses and the binding is rebuilt, and a timing '
        'stream silent for over 60 s ends the share with exit 75. Once that record exists (terminal state finished or '
        'controlled_stopped, naming the bound run), production stops watching MTR for the rest of the run: the share in flight '
        'continues and writes <receipt>.mtr_end.json with the record\'s path and SHA-256; later shares and a parent restart skip '
        'the MTR process and sample checks and write the record\'s path and SHA-256 into their MTR receipts. If the record already '
        'exists when seed 08\'s parent starts, the parent writes it into MTR_BASELINE.json in place of a timing baseline. An end '
        'record that names another run refuses. Residual risk, as for seed 07 (supplement 03 section 2): if MTR\'s last checkpoint '
        'save leaves its stream silent for over 60 s before the end record appears, the share in flight still ends with exit 75, '
        'and the remaining shares resume with no code change under an authorization the owner gives at that time.',
        f'Continuation form (i), owner ruling {i["rulings07"]} as extended to seed 08 by {i["rulings08"]}: '
        f'run_cl807_resume_memory_v5.py derived for seed 08 ({code["run_cl807_resume_memory_v5.py"]}) and '
        f'cl807_mig_memory_admission_v5.py unchanged ({code["cl807_mig_memory_admission_v5.py"]}) are staged beside the entry. A '
        'continuation file that binds them needs the parent\'s MTR_BASELINE.json digest; it is written after the parent starts, as '
        f'for seeds 06 and 07 (seed 06\'s {i["continuation06"]}, minimum_free_bytes {cont06["minimum_free_bytes"]}). Owner ruling 4 '
        f'of 2026-12-07 11:03 (OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt {i["rulings1103"]}) authorized seed 07\'s '
        'continuation file together with seed 07\'s signed release; it does not name seed 08. The owner is asked to state at '
        'signing whether it extends to seed 08; without that statement, seed 08\'s continuation file waits for a separate owner '
        'authorization.',
        f'NAS input: new seed-08 binding and copy receipt with the content identity of seeds 06 and 07 (INDEX {INDEX}, 2915 '
        'windows, 2916 files); the receipt bytes equal seed 07\'s and seed 06\'s because the receipt carries no seed or time; the '
        'binding differs from seed 07\'s in seed and copy_receipt_path alone.',
        f'Order: seed 08 production takes the MIG only after seed 07 production (production_s20261007_r1, release r2 '
        f'{i["approved07"]}) has exited and left the MIG, in the handoff GPU order (08 certificate, CL807 07 noise, CL807 08 '
        'noise); there is no pre-emption. If this release is signed while seed 07 production runs, seed 08 waits.',
        f'Derivation, owner ruling {i["rulings08"]}: the entry, NAS module, MTR control module and continuation wrapper are seed '
        f'07\'s signed release r2 files ({i["approved07"]}; approval record {i["approval07"]}) with counted replacements of '
        'seed-identity constants 07 -> 08 alone, and the memory admission module is the same bytes. The share computation and '
        'noise sampling code is AST-identical to seed 07\'s (CHECK_S08_PREP_AST_OUTPUT.txt '
        f'{digest(raw["ast"])}): no allowed change lies inside the entry\'s Production class, and the 08 gate bundle differs '
        'from seed 07\'s in the bindings file, the gate plan and the seed-bound gate script alone, the last differing from '
        'run_cl807_s07.py in SEED, BINDINGS_SHA and the seed in one message.',
    ]
    release = dict(rel7, approval_record=None, approval_record_sha256=None, status='DRAFT_NOT_RELEASED',
                   destination='/tmp3/thsxw_wf/cl807/production_s20261008_r1', run_name='production_s20261008_r1',
                   seed=20261008, entry_sha256=code['run_cl807_production_nas_r4.py'], source_wave_sha256=WAVE08,
                   source_manifest_sha256=MAN08,
                   nas_input=dict(binding_path=f'{REMOTE}/{NAMES["nas"]}', binding_sha256=digest(nas_raw),
                                  module_sha256=code['cl807_nas_input_r1.py']),
                   training_control=dict(binding_path=f'{REMOTE}/{NAMES["mtr"]}', binding_sha256=digest(mtr_raw),
                                         module_sha256=code['cl807_mtr_record_r4.py']),
                   statements=statements)
    rel_changed = sorted(k for k in release if release[k] != rel7[k])
    need(set(release) == set(rel7) and rel_changed == sorted([
        'approval_record', 'approval_record_sha256', 'status', 'destination', 'run_name', 'seed', 'entry_sha256',
        'source_wave_sha256', 'source_manifest_sha256', 'nas_input', 'training_control', 'statements']),
        f'release change set differs: {rel_changed}')
    release_raw = json.dumps(release, sort_keys=True, indent=2).encode() + b'\n'

    out = {NAMES['receipt']: receipt_raw, NAMES['nas']: nas_raw, NAMES['mtr']: mtr_raw, NAMES['release']: release_raw}
    sums = {}
    for name, data in out.items():
        sums[name] = write_new(PREP / name, data)
    sums.update(code)
    order = CODE_FILES + list(NAMES.values())
    listing = ''.join(f'{sums[n]}  {n}\n' for n in order).encode()
    prep_sha = write_new(PREP / 'PREP_SHA256.txt', listing)

    batch = f'mkdir {REMOTE}\n' + ''.join(f'put "{(PREP / n).as_posix()}" {REMOTE}/{n}\n' for n in order + ['PREP_SHA256.txt'])
    batch_sha = write_new(REC / 'upload_s08_prep_142.batch', batch.encode())

    spec = importlib.util.spec_from_file_location('build_s07_prep_materials_r1', INPUTS['builder07r1'][0])
    b1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b1)
    template = b1.PLAN_TEMPLATE
    for old, new, count in PLAN_EDITS:
        need(template.count(old) == count, f'plan template count differs for {old[:60]!r}: {template.count(old)}')
        template = template.replace(old, new)
    need(template.count('s07_') == 3 and template.count('20261007') == 3 and 's07_gates_r1' not in template
         and 'CL807_S07_' not in template, 'plan template keeps another seed-07 token')
    checks = ''.join(f"  '{sums[n]}' \"$root/{n}\" \\\n" for n in order)
    script = template.replace('@@CHECKS@@', checks).replace('@@PREP_SHA@@', prep_sha).replace(
        '@@RELEASE@@', NAMES['release']).replace('@@RELEASE_SHA@@', sums[NAMES['release']]).replace(
        '@@NAS@@', NAMES['nas']).replace('@@WAVE07@@', WAVE08).replace('@@MAN07@@', MAN08)
    need('@@' not in script, 'plan template placeholder left')
    plan_sha = write_new(REC / 'plan_s08_prep_candidate_142.sh', script.encode())

    for name in order:
        print('PREP_FILE', name, sums[name])
    print('PREP_FILE PREP_SHA256.txt', prep_sha)
    print('NAS_BINDING_CHANGED_KEYS', changed)
    print('MTR_READING', q['at'], 'same_process_and_run_as_s07_binding', not differ, 'run_end_record', q['run_end_record'],
          'baseline_age_s', q['baseline_age_s'])
    print('MTR_BINDING_CHANGED_KEYS_VS_S07', mtr_changed)
    print('RELEASE_CHANGED_KEYS_VS_S07_SIGNED_R2', rel_changed)
    print('RELEASE', NAMES['release'], sums[NAMES['release']], 'status', release['status'], 'shares', len(release['shares']),
          'statements', len(statements))
    print('GENERATED upload_s08_prep_142.batch', batch_sha)
    print('GENERATED plan_s08_prep_candidate_142.sh', plan_sha)
    print('BUILD_RESULT PASS')


if __name__ == '__main__':
    main()
