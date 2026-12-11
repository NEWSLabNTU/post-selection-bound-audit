"""Row Q1: the seed request binds the seed's checkpoint and model check, seed 06's inputs, and supplement 01.

Usage: check_seed_request.py 07|08 prepare|execution
Must-fail cases (each must be refused): the same request carrying seed 06's checkpoint digest; seed 06's
model-check path; seed 06's work root.
"""
from pathlib import Path
from hashlib import sha256
import copy, json, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
SUPP01 = T5 / 'cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md'


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def problems(seed2, stage, r, d):
    seed = '202610' + seed2
    r6 = load(S06 / 'PREPARE_REQUEST.json')
    step1 = load(BASE / 'records/STEP1_SUMMARY.json')['files']
    bind = load(d / 'package/PRODUCTION_BINDINGS.json')
    manifest = load(d / 'PACKAGE_MANIFEST.json')
    if seed2 == '07':
        dl = load(T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json')
    else:
        dl = load(T5 / 'cl788_wayformer_ledger_stage_b/records/s08_disposition_142_copies_20261206_02/DELIVERY.json')
    work = '/tmp3/thsxw_wf/cl788/controls_s%s_20261207_01' % seed2
    out = []
    def need(cond, what):
        if not cond:
            out.append(what)
    keys = set(r6) | ({'preparation_config_sha256', 'prepared_binding_sha256'} if stage == 'execution' else set())
    need(set(r) == keys, 'key set differs from seed 06 request')
    need(r.get('schema') == 'cl788-s%s-label-free-controls-v1' % seed2, 'schema')
    need(r.get('seed') == int(seed), 'seed')
    need(r.get('work') == work, 'work root')
    ck = bind['checkpoints'][seed]
    need(r.get('checkpoint') == dict(path=ck['path'], sha256=ck['sha256']), 'checkpoint differs from the seed bindings')
    need(r.get('checkpoint', {}).get('sha256') == step1['checkpoint_%s' % seed2]['observed'], 'checkpoint differs from the step-1 file digest')
    others = {v['sha256'] for k, v in bind['checkpoints'].items() if k != seed}
    need(r.get('checkpoint', {}).get('sha256') not in others, "checkpoint digest is another seed's")
    mc = dl['artefacts']['model_check']
    need(r.get('original_control') == dict(path=mc['path'], sha256=mc['sha256']), 'model check differs from the delivery')
    need(r.get('original_control', {}).get('sha256') == step1['model_check_%s' % seed2]['observed'], 'model check differs from step 1')
    need(('/seed_%s/' % seed) in r.get('original_control', {}).get('path', ''), 'model check is not in the seed folder')
    need(r.get('model_bindings') == dict(path=work + '/package/PRODUCTION_BINDINGS.json', sha256=manifest['PRODUCTION_BINDINGS.json']), 'model bindings')
    for k in ('cache', 'preflight', 'speed', 'minimum_free_bytes', 'registered_method', 'historical_field'):
        need(r.get(k) == r6[k], k + ' differs from seed 06 request')
    need(r.get('authorization') == dict(dispatch=SUPP01.name, sha256=sha(SUPP01)), 'authorization')
    need(r.get('package_files') == manifest, 'package files differ from the manifest')
    if stage == 'execution':
        need(r.get('preparation_config_sha256') == sha(d / 'PREPARE_REQUEST.json'), 'preparation request digest')
        need(r.get('prepared_binding_sha256') == sha(d / 'records/prepared_01/BINDING.json'), 'prepared binding digest')
    return out


def main(seed2, stage):
    d = BASE / ('s' + seed2)
    path = d / ('PREPARE_REQUEST.json' if stage == 'prepare' else 'EXECUTION_REQUEST.json')
    r = load(path)
    r6 = load(S06 / 'PREPARE_REQUEST.json')
    real = problems(seed2, stage, r, d)
    negatives = {}
    for label, field, value in [("seed 06's checkpoint digest", ('checkpoint', 'sha256'), r6['checkpoint']['sha256']),
                                ("seed 06's model-check path", ('original_control', 'path'), r6['original_control']['path']),
                                ("seed 06's work root", ('work',), r6['work'])]:
        bad = copy.deepcopy(r)
        if len(field) == 2:
            bad[field[0]][field[1]] = value
        else:
            bad[field[0]] = value
        negatives[label] = problems(seed2, stage, bad, d)
    print(json.dumps(dict(seed2=seed2, stage=stage, request=str(path), request_sha256=sha(path), problems=real,
                          must_fail=negatives), indent=1))
    ok = not real and all(negatives.values())
    print('RESULT:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
