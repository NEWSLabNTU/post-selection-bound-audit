"""CL v0.88.1 P2 review fixtures (NOT deploy candidates).  Builds, in this folder only, a hypothetical record and a
hypothetical config of the B structure (prompt section 2), each file named NOT_A_DEPLOY_CANDIDATE_* and marked so
inside, then runs the UNCHANGED driver v4.1 functions on them:
  1. load_config (check_resume_config + unbound) on the hypothetical config: accepted?
  2. resume_exception_problems (dev-v1 entry): with the record / three sources pointed at local copies (same full SHA),
     are the ruling-record problems gone?  Every other binding keeps its server path; its problems are listed as
     environment noise here (the success case with valid fixtures is the WSL test, section 5).
  3. the name rule user_sources[*].name == Path(ruling_sources[*].path).name for a runtime-dir path;
  4. counter-checks: the old record (old execution_list), two sources only, a reordered source list.
Writes NOT_A_DEPLOY_CANDIDATE_* and ../evidence/review_check.json.  Run: python -B review_check.py"""
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
DRIVER = T5 / 'cl83_driver_v4_1' / 'serial_driver.py'
DEPLOY = T5 / 'cl76_supplement_6_7' / 'deploy' / 'task_CL76_supplement_v1'
DRAFT = T5 / 'cl88_c2r_tools' / 'config' / 'SERIAL_CONFIG_C2R_v4_1_DRAFT.json'
DRAFT_SHA = '71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c'
OLD_REC = T5 / 'cl83_driver_v4_1' / 'ruling' / 'RESUME_EXCEPTION_RULING_dev-v1.json'
NOTE = TOOLS / 'APPROVAL_NOTE_CL_v0_88_1.md'
NOTE_SHA = '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a'
RUNTIME = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/'
LOCAL = {'APPROVAL_NOTE_CL_v0_83.md': T5 / 'cl83_driver_v4_1' / 'APPROVAL_NOTE_CL_v0_83.md',
         'PROMPT_CL_v0_83_driver_v4_1_local.md': T5 / 'cl83_driver_v4_1' / 'PROMPT_CL_v0_83_driver_v4_1_local.md',
         'APPROVAL_NOTE_CL_v0_88_1.md': NOTE}
MARK = 'NOT_A_DEPLOY_CANDIDATE: CL v0.88.1 P2 review fixture only; never deployed, never used as the C-2R config/record'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_driver():
    sys.path[:0] = [str(DEPLOY)]
    spec = importlib.util.spec_from_file_location('serial_driver', DRIVER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write(name, obj):
    raw = json.dumps(obj, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8')
    (HERE / name).write_bytes(raw)
    return HERE / name, sha(raw)


def ruling_only(problems):
    return [p for p in problems if p.startswith(('ruling record', 'user source', 'ruling_record', 'ruling_source'))]


def main():
    S = load_driver()
    draft_raw = DRAFT.read_bytes()
    assert sha(draft_raw) == DRAFT_SHA and sha(NOTE.read_bytes()) == NOTE_SHA
    old = json.loads(OLD_REC.read_bytes())
    rec = copy.deepcopy(old)
    rec['execution_list'] = ['train-s02-batch-0003', 'train-s02-batch-0004', 'train-s02-batch-0005', 'train-s02-batch-0001']
    rec['ruling_id'] = 'NOT_A_DEPLOY_CANDIDATE-review'
    rec['status'] = MARK
    rec['user_sources'].append({'name': 'APPROVAL_NOTE_CL_v0_88_1.md', 'sha256': NOTE_SHA,
                                'must_contain': ['批准 CL v0.88.1：C-2R 本地继续执行。']})
    rec_path, rec_sha = write('NOT_A_DEPLOY_CANDIDATE_record.json', rec)

    cfg = json.loads(draft_raw)
    cfg['status'] = MARK
    s = cfg['resume']['stopped_pending_ruling'][0]
    s['ruling_record'] = {'path': RUNTIME + 'RESUME_EXCEPTION_RULING_dev-v1_c2r.json', 'sha256': rec_sha}
    s['ruling_sources'].append({'path': RUNTIME + 'APPROVAL_NOTE_CL_v0_88_1.md', 'sha256': NOTE_SHA})
    cfg_path, cfg_sha = write('NOT_A_DEPLOY_CANDIDATE_config.json', cfg)

    out = {'mark': MARK, 'driver_sha256': sha(DRIVER.read_bytes()),
           'fixtures': {'record': [rec_path.name, rec_sha], 'config': [cfg_path.name, cfg_sha]}}
    try:
        loaded = S.load_config(str(cfg_path), cfg_sha)
        out['load_config'] = {'result': 'ACCEPTED', 'unbound': S.unbound(loaded)}
    except SystemExit as exc:
        out['load_config'] = {'result': 'REFUSED', 'message': str(exc)}
        loaded = None

    def run(entry, record_file, label):
        e = copy.deepcopy(entry)
        e['ruling_record'] = {'path': str(record_file), 'sha256': sha(Path(record_file).read_bytes())}
        e['ruling_sources'] = [{'path': str(LOCAL[Path(b['path']).name]), 'sha256': b['sha256']} for b in e['ruling_sources']]
        problems, ev = S.resume_exception_problems(cfg, e, {}, Path(cfg['control_dir']), None)
        return {'case': label, 'ruling_problems': ruling_only(problems),
                'environment_noise': [p for p in problems if p not in ruling_only(problems)],
                'ruling_id_read': ev.get('ruling_id'),
                'sources_read': {k: v.get('sha256_read') for k, v in ev.items() if k.startswith('ruling_source_')}}

    entry = cfg['resume']['stopped_pending_ruling'][0]
    out['b_structure'] = run(entry, rec_path, 'B: new record + three sources')
    out['name_rule'] = [{'path': b['path'], 'basename': Path(b['path']).name,
                         'record_name': x['name'], 'equal': Path(b['path']).name == x['name']}
                        for b, x in zip(entry['ruling_sources'], rec['user_sources'])]
    # counter-checks
    out['counter_old_record'] = run(entry, OLD_REC, 'old record 790968ed with the new config')
    two = copy.deepcopy(entry)
    two['ruling_sources'] = two['ruling_sources'][:2]
    out['counter_two_sources'] = run(two, rec_path, 'config lists two sources, record three')
    swapped = copy.deepcopy(entry)
    swapped['ruling_sources'] = [swapped['ruling_sources'][i] for i in (1, 0, 2)]
    out['counter_reordered'] = run(swapped, rec_path, 'config sources reordered')
    out['closed'] = (out['load_config']['result'] == 'ACCEPTED' and not out['load_config']['unbound']
                     and out['b_structure']['ruling_problems'] == [] and all(n['equal'] for n in out['name_rule'])
                     and bool(out['counter_old_record']['ruling_problems']) and bool(out['counter_two_sources']['ruling_problems'])
                     and bool(out['counter_reordered']['ruling_problems']))
    (TOOLS / 'evidence' / 'review_check.json').write_bytes(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8'))
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
