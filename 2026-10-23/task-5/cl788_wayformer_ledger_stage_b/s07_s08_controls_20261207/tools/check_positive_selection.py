"""Row Q2: the prepared positive selection and input records repeat seed 06's; runs before finalize, i.e. before any forward.

Usage: check_positive_selection.py 07|08
Must-fail: the same selection with slot 2.
"""
from pathlib import Path
from hashlib import sha256
import copy, json, sys

T5 = Path(__file__).resolve().parents[3]
S06 = T5 / 'cl788_wayformer_ledger_stage_b/s06_controls_20261205'
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
SAME_AS_06 = ['A_INPUTS.json', 'B_INPUTS.json', 'A_BATCHES.json', 'B_BATCHES.json', 'BATCH_INPUTS.json', 'BATCH_LAYOUTS.json']


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


def selection_problems(sel, sel06):
    out = []
    if sel != sel06:
        out.append('selection differs from seed 06: ' + repr(sorted(k for k in set(sel) | set(sel06) if sel.get(k) != sel06.get(k))))
    want = dict(arm_ordinal=0, slot=1, object_id='d6a9f218d62f55bf', perturbation='P1', constant=7)
    for k, v in want.items():
        if sel.get(k) != v:
            out.append('supplement value differs: ' + k)
    if not str(sel.get('window_id', '')).startswith('00a5a6579eb9'):
        out.append('supplement value differs: window prefix')
    return out


def main(seed2):
    d = BASE / ('s' + seed2)
    P = d / 'records/prepared_01'
    out = []
    raw = (BASE / ('records/DEPLOY_PREPARE_S%s_RAW.txt' % seed2)).read_text(encoding='utf-8')
    rows = [json.loads(x.split(' ', 1)[1]) for x in raw.splitlines() if x.startswith('S%s_CONTROLS_PREPARED ' % seed2)]
    if len(rows) != 1:
        out.append('exactly one prepared event required')
    elif rows[0]['binding']['sha256'] != sha(P / 'BINDING.json'):
        out.append('read-back binding differs from the prepared event')
    b = load(P / 'BINDING.json')
    for name, ref in b['ordered'].items():
        if sha(P / name) != ref['sha256']:
            out.append('read-back file differs from binding: ' + name)
    if sha(P / 'POSITIVE_SELECTION.json') != b['positive_selection']['sha256']:
        out.append('positive record differs from binding')
    req = load(d / 'PREPARE_REQUEST.json')
    checks = dict(seed=b.get('seed') == int('202610' + seed2), checkpoint=b.get('checkpoint') == req['checkpoint'],
                  config=b.get('config_sha256') == sha(d / 'PREPARE_REQUEST.json'), no_forward=b.get('no_forward_executed') is True,
                  package=b.get('package_files') == load(d / 'PACKAGE_MANIFEST.json'))
    out += ['binding field differs: ' + k for k, v in checks.items() if not v]
    for name in SAME_AS_06:
        if (P / name).read_bytes() != (S06 / 'records/prepared_01' / name).read_bytes():
            out.append('prepared record differs from seed 06: ' + name)
    sel = load(P / 'POSITIVE_SELECTION.json')['selection']
    sel06 = load(S06 / 'records/prepared_01/POSITIVE_SELECTION.json')['selection']
    out += selection_problems(sel, sel06)
    bad = copy.deepcopy(sel)
    bad['slot'] = 2
    negative = selection_problems(bad, sel06)
    print(json.dumps(dict(seed2=seed2, binding_sha256=sha(P / 'BINDING.json'), positive_sha256=sha(P / 'POSITIVE_SELECTION.json'),
                          selection=sel, problems=out, must_fail_slot_2=negative), indent=1))
    ok = not out and bool(negative)
    print('RESULT:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main(sys.argv[1])
