r"""CL807 seed 07, release r2 (supplement 03 041beb1f, owner decisions OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt):
stage r2 in records/s07_production_prep_r2 (new) beside r1, which is read and never written.

Inputs, each checked by digest:
- r1's ten staged files, against r1's PREP_SHA256.txt (4a13f2a1) and release (89467f63);
- the r2 MTR control module records/s07_prep_tools_r2/cl807_mtr_record_r4.py (digest given on the command line);
- r1's plan-check generator (records/s07_prep_tools/build_s07_prep_materials.py) for its PLAN_TEMPLATE;
- the MTR identity reading taken again with r1's unchanged read-only query (path on the command line);
- supplement 03, the owner decisions on it, owner rulings 11:03, dispatch 46d78c38 (for the statements).

Writes (exclusive; an existing output stops the build), all in records/s07_production_prep_r2 unless named:
- byte copies of r1: run_cl807_production_nas_r4.py, run_cl807_resume_memory_v5.py, cl807_mig_memory_admission_v5.py,
  NAS_COPY_RECEIPT_S07.json, MTR_WATCH_BINDING_S07_RECORD_r1.json (the MTR binding has no folder field; carried only if the
  new reading shows the same process, run and timing source, and no end record);
- cl807_nas_input_r1.py: r1's bytes with its one folder constant s07_production_prep_r1 -> s07_production_prep_r2;
- cl807_mtr_record_r4.py: the r2 module;
- NAS_INPUT_BINDING_S07_r2.json: r1's binding with copy_receipt_path in the r2 folder, nothing else changed;
- PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json: r1's fields with the new paths and digests, status DRAFT_NOT_RELEASED,
  statements 4, 5 and 7 replaced and one added;
- PREP_SHA256.txt; records/upload_s07_prep_r2_142.batch; records/plan_s07_prep_r2_candidate_142.sh (r1's template with
  the folder name and the generator name replaced).
Stops: an input digest differs; the MTR reading differs from r1's binding or shows an end record (nothing is written).

usage: python -I -B build_s07_prep_r2.py <mtr_module_sha256> <mtr_identity_raw>
"""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

TASK = Path(__file__).resolve().parents[2]
REC = TASK / 'records'
R1 = REC / 's07_production_prep_r1'
R2 = REC / 's07_production_prep_r2'
REMOTE1 = '/tmp3/thsxw_wf/cl807/s07_production_prep_r1'
REMOTE2 = '/tmp3/thsxw_wf/cl807/s07_production_prep_r2'
MODULE = REC / 's07_prep_tools_r2/cl807_mtr_record_r4.py'
INPUTS = {
    'prep1': (R1 / 'PREP_SHA256.txt', '4a13f2a1ad1f1a337f8b1d326ad25415141186b1e3c148e886d19618f7a397b1'),
    'release1': (R1 / 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r1.json', '89467f63bcb682b77790792fca255783ecc21e5fb1bb21bc9a17008b1a70c1fa'),
    'builder1': (REC / 's07_prep_tools/build_s07_prep_materials.py', '8f3ed1443654bde3d15de846cd492ad6aea55f5131ee131da4079ad8e589fca4'),
    'supp03': (TASK / 'SUPPLEMENT_03_CL807_S07_STEP6_MTR_END_AND_CONTROLS_FIRST.md', '041beb1fa8d11333c66b234fdf33ecb78657741965eb4e473cf7f3f9ccc70cf4'),
    'decisions': (REC / 'OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt', '8d0909a572d14cb956f2e538aac45c8a6fd84c06cc4218ad979a07385196b6f9'),
    'rulings1103': (REC / 'OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt', 'ce5e5bf925ec6abf4c4cc26290d87e912983b30f61700cbb441184b8bb607fe8'),
}
COPIED = ['run_cl807_production_nas_r4.py', 'run_cl807_resume_memory_v5.py', 'cl807_mig_memory_admission_v5.py',
          'NAS_COPY_RECEIPT_S07.json', 'MTR_WATCH_BINDING_S07_RECORD_r1.json']
ORDER = ['run_cl807_production_nas_r4.py', 'cl807_nas_input_r1.py', 'cl807_mtr_record_r4.py', 'run_cl807_resume_memory_v5.py',
         'cl807_mig_memory_admission_v5.py', 'NAS_COPY_RECEIPT_S07.json', 'NAS_INPUT_BINDING_S07_r2.json',
         'MTR_WATCH_BINDING_S07_RECORD_r1.json', 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json']
SAME_MTR = ['pid', 'pid_start_ticks', 'command', 'run_id', 'timing_path', 'timing_device', 'timing_inode', 'config_path',
            'producer', 'gpu_uuid', 'output', 'lineage_path', 'run_start_identity', 'registered_comparison_sha256']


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
    module_sha, mtr_raw_path = sys.argv[1], Path(sys.argv[2])
    raw = {}
    for key, (path, want) in INPUTS.items():
        raw[key] = path.read_bytes()
        need(want is None or digest(raw[key]) == want, f'input digest differs: {path}')
    sums1 = dict(reversed(r.split('  ', 1)) for r in raw['prep1'].decode().splitlines())
    r1 = {}
    for name, want in sums1.items():
        r1[name] = (R1 / name).read_bytes()
        need(digest(r1[name]) == want, f'r1 file differs from PREP_SHA256: {name}')
    module = MODULE.read_bytes()
    need(digest(module) == module_sha, 'r2 MTR module digest differs from the command line')
    need(not R2.exists(), 'r2 folder exists')
    for name in ('upload_s07_prep_r2_142.batch', 'plan_s07_prep_r2_candidate_142.sh'):
        need(not (REC / name).exists(), f'output exists: {name}')

    # MTR reading again with r1's query: same process, run and timing source; no end record.
    lines = [r for r in mtr_raw_path.read_text(encoding='utf-8').splitlines() if r.startswith('CL807_S07_MTR_IDENTITY ')]
    need(len(lines) == 1, f'MTR identity lines: {len(lines)}')
    q = json.loads(lines[0].split(' ', 1)[1])
    mtr1 = json.loads(r1['MTR_WATCH_BINDING_S07_RECORD_r1.json'])
    q_cmp = dict(q, config_sha256=q['config_sha256_argument'])
    differ = [k for k in SAME_MTR + ['config_sha256'] if q_cmp.get(k) != mtr1.get(k)]
    need(q['run_end_record'] is False, 'MTR run_end_record exists at the r2 reading: report before staging')
    need(not differ, f'MTR process differs from r1 binding in {differ}: rebuild with r1 query and report')

    nas_text = r1['cl807_nas_input_r1.py'].decode('utf-8')
    need(nas_text.count('s07_production_prep_r1') == 1, 'NAS module folder constant count differs')
    nas_module = nas_text.replace('s07_production_prep_r1', 's07_production_prep_r2').encode('utf-8')
    nas1 = json.loads(r1['NAS_INPUT_BINDING_S07_r1.json'])
    need(json.dumps(nas1, indent=2).encode() + b'\n' == r1['NAS_INPUT_BINDING_S07_r1.json'], 'r1 NAS binding serialization not reproduced')
    nas2 = dict(nas1, copy_receipt_path=f'{REMOTE2}/NAS_COPY_RECEIPT_S07.json')
    need(sorted(k for k in nas2 if nas2[k] != nas1[k]) == ['copy_receipt_path'], 'NAS binding change set differs')
    nas_raw = json.dumps(nas2, indent=2).encode() + b'\n'

    out = {name: r1[name] for name in COPIED}
    out['cl807_nas_input_r1.py'] = nas_module
    out['cl807_mtr_record_r4.py'] = module
    out['NAS_INPUT_BINDING_S07_r2.json'] = nas_raw

    rel1 = json.loads(raw['release1'])
    need(json.dumps(rel1, sort_keys=True, indent=2).encode() + b'\n' == raw['release1'], 'r1 release serialization not reproduced')
    st = list(rel1['statements'])
    need(len(st) == 7 and st[3].startswith('MTR, dispatch section 6 item 3') and st[4].startswith('Continuation form (i)')
         and st[6].startswith('No pre-emption'), 'r1 statement order differs')
    end_path = f'{mtr1["output"]}/runs/{mtr1["run_id"]}/run_end_record.json'
    dec, rul, sup = digest(raw['decisions']), digest(raw['rulings1103']), INPUTS['supp03'][1]
    st[3] = (f'MTR, dispatch section 6 item 3 and supplement 03 ({sup}) decision 1, signed by the owner: mtr_excess_action record_only, '
             f'as for seed 06. The training control binds MTR pid {mtr1["pid"]} (start ticks {mtr1["pid_start_ticks"]}), run '
             f'{mtr1["run_id"]}, as read at {mtr1["at"]} and read again unchanged at {q["at"]}. Until that run\'s own end record '
             f'{end_path} exists, every MTR check acts as in r1: if the bound process is not the live MTR process at parent start the '
             'control module refuses and the binding is rebuilt, and a timing stream silent for over 60 s ends the share with exit 75. '
             'Once that record exists (terminal state finished or controlled_stopped, naming the bound run), production stops watching '
             'MTR for the rest of the run: the share in flight continues and writes <receipt>.mtr_end.json with the record\'s path and '
             'SHA-256; later shares and a parent restart skip the MTR process and sample checks and write the record\'s path and SHA-256 '
             'into their MTR receipts. An end record that names another run refuses. Residual risk, reported and not fixed (supplement 03 '
             'section 2): if MTR\'s last checkpoint save leaves its stream silent for over 60 s before the end record appears, the share in '
             'flight still ends with exit 75, and the remaining shares resume with no code change under an authorization the owner gives '
             'at that time.')
    need(st[4].count('; it is written only after the parent starts and only under a separate owner authorization, as seed 06\'s was (') == 1,
         'r1 continuation sentence differs')
    st[4] = st[4].replace('; it is written only after the parent starts and only under a separate owner authorization, as seed 06\'s was (',
                          '; it is written after the parent starts, as seed 06\'s was (')
    st[4] += (f' Owner ruling 4 of 2026-12-07 11:03 (OWNER_RULINGS_S07_S08_SUPP01_20261207_1103.txt {rul}), restated for r2 '
              f'(OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt {dec}): the continuation file is authorized together with the release the '
              'owner signs, with no separate request (续跑文件随我签署的放行单一起'
              '获得授权，不另行请示).')
    st[6] = (f'Order at seed 08\'s exit, supplement 03 decision 2 as signed by the owner without its sentence placing the CL137 writeback '
             f'comparison after seed 07 production (OWNER_DECISIONS_S07_SUPP03_20261207_1205.txt {dec}; owner ruling 3 of 11:03, {rul}): '
             'when seed 08\'s GPU segment exits, the MIG runs supplement 01\'s seed-07 control, seed-08 control and seed-07 CL137 writeback '
             'comparison in that order, each under supplement 01\'s admission; seed 07 production follows them once this release is signed. '
             'A control that fails its own checks is handled under supplement 01 and does not hold seed 07 production.')
    st.append(f'Revision: release r2 replaces r1 ({INPUTS["release1"][1]}) for signing. r2 is staged in s07_production_prep_r2; '
              'r1\'s folders on the PC and on 142 are not written. The entry, the continuation wrapper, the memory admission module, the '
              'NAS copy receipt and the MTR binding are r1\'s bytes; the NAS module and NAS binding differ in their folder fields alone; '
              'the MTR control module carries the end handling.')
    rel2 = dict(rel1, statements=st)
    rel2['nas_input'] = dict(binding_path=f'{REMOTE2}/NAS_INPUT_BINDING_S07_r2.json', binding_sha256=digest(nas_raw),
                             module_sha256=digest(nas_module))
    rel2['training_control'] = dict(binding_path=f'{REMOTE2}/MTR_WATCH_BINDING_S07_RECORD_r1.json',
                                    binding_sha256=rel1['training_control']['binding_sha256'], module_sha256=digest(module))
    need(rel2['training_control']['binding_sha256'] == digest(r1['MTR_WATCH_BINDING_S07_RECORD_r1.json']), 'MTR binding digest differs')
    need(set(rel2) == set(rel1) and rel2['status'] == 'DRAFT_NOT_RELEASED' and rel2['approval_record'] is None, 'release r2 shape differs')
    changed = sorted(k for k in rel2 if rel2[k] != rel1[k])
    need(changed == ['nas_input', 'statements', 'training_control'], f'release r2 changed keys differ: {changed}')
    out['PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json'] = json.dumps(rel2, sort_keys=True, indent=2).encode() + b'\n'

    R2.mkdir()
    sums = {name: write_new(R2 / name, out[name]) for name in ORDER}
    listing = ''.join(f'{sums[n]}  {n}\n' for n in ORDER).encode()
    prep_sha = write_new(R2 / 'PREP_SHA256.txt', listing)
    batch = f'mkdir {REMOTE2}\n' + ''.join(f'put "{(R2 / n).as_posix()}" {REMOTE2}/{n}\n' for n in ORDER + ['PREP_SHA256.txt'])
    batch_sha = write_new(REC / 'upload_s07_prep_r2_142.batch', batch.encode())

    spec = importlib.util.spec_from_file_location('build_s07_prep_materials_r1', INPUTS['builder1'][0])
    b1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b1)
    template = b1.PLAN_TEMPLATE
    need(template.count('s07_production_prep_r1') == 3 and template.count('build_s07_prep_materials.py') == 1, 'r1 plan template differs')
    template = template.replace('s07_production_prep_r1', 's07_production_prep_r2').replace('build_s07_prep_materials.py',
                                                                                          'build_s07_prep_r2.py')
    checks = ''.join(f"  '{sums[n]}' \"$root/{n}\" \\\n" for n in ORDER)
    script = template.replace('@@CHECKS@@', checks).replace('@@PREP_SHA@@', prep_sha).replace(
        '@@RELEASE@@', 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json').replace(
        '@@RELEASE_SHA@@', sums['PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json']).replace(
        '@@NAS@@', 'NAS_INPUT_BINDING_S07_r2.json').replace('@@WAVE07@@', b1.WAVE07).replace('@@MAN07@@', b1.MAN07)
    need('@@' not in script, 'plan template placeholder left')
    plan_sha = write_new(REC / 'plan_s07_prep_r2_candidate_142.sh', script.encode())

    for name in ORDER:
        print('PREP_R2_FILE', name, sums[name], 'r1_bytes' if name in COPIED else 'changed')
    print('PREP_R2_FILE PREP_SHA256.txt', prep_sha)
    print('MTR_READING_R2', q['at'], 'same_as_r1_binding', not differ, 'run_end_record', q['run_end_record'])
    print('NAS_BINDING_CHANGED_KEYS', ['copy_receipt_path'])
    print('RELEASE_R2_CHANGED_KEYS', changed, 'statements', len(st), 'status', rel2['status'])
    print('GENERATED upload_s07_prep_r2_142.batch', batch_sha)
    print('GENERATED plan_s07_prep_r2_candidate_142.sh', plan_sha)
    print('BUILD_R2_RESULT PASS')


if __name__ == '__main__':
    main()
