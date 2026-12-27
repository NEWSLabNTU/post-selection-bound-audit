"""Check the real 118 run c1 from the saved read_118_c1.sh output (derived from check_mig_run_r3.py).
usage: python -B check_mig_run.py READ_STDOUT            -> PASS/FAIL per row, readings, exit 1 on FAIL
       python -B check_mig_run.py --selftest READ_STDOUT -> each row's single-field violation must be judged FAIL
"""
import copy
import json
import re
import sys

CKPT = 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb'
DEVICE = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
PLAN = 'f731e609c56db8145027d4bcda6cb657557748d9f3cf6b7d218e9b124cc3b947'


def parse(path):
    txt = open(path, encoding='utf-8', errors='replace').read()
    d = {'cmp': [json.loads(x[4:]) for x in txt.splitlines() if x.startswith('CMP ')]}
    m = re.search(r'^== SUMMARY_MIG\.json\n(\{.*\})$', txt, re.M)
    d['summary'] = json.loads(m.group(1)) if m else {}
    m = re.search(r'^CHAIN_DONE\.json: (\{.*\})$', txt, re.M)
    d['chain'] = json.loads(m.group(1)) if m else {}
    m = re.search(r'^sup\.rc: (\S+)', txt, re.M)
    d['sup_rc'] = m.group(1) if m else None
    return d


def stage(d, name):
    return next((s for s in d['summary'].get('stages', []) if s['name'] == name), {})


def warm(d):
    s = d['summary']
    return [w for e in s.get('events', []) for w in e.get('warm', [])] or d.get('warm', [])


ROWS = [
    ('B1', 'supervisor exit 0 and the chain recorded it', lambda d: d['sup_rc'] == '0' and d['chain'].get('sup_rc') == 0,
     lambda d: d.update(sup_rc='6')),
    ('B2', 'GPU time from first CUDA init to last worker exit <= 1800 s', lambda d: 0 < d['summary'].get('gpu_s', 1e9) <= 1800,
     lambda d: d['summary'].update(gpu_s=1801.0)),
    ('B3', 'seed-06 epoch-40 weights, plan bytes, no labels', lambda d: d['summary'].get('model', {}).get('checkpoint_sha256') == CKPT
     and d['summary'].get('model', {}).get('checkpoint_epoch') == 40 and d['summary'].get('plan_sha256') == PLAN and d['summary'].get('labels_read') is False,
     lambda d: d['summary']['model'].update(checkpoint_epoch=39)),
    ('B4', 'every worker on the 118 GPU1 RTX 4090, FP32 highest, strict determinism off (a1 conditions)',
     lambda d: len(d['warm']) == 16 and all('4090' in w['device_name']
                                            and w.get('device_count') == 1 and w.get('cuda_visible_devices') == DEVICE
                                            and w['flags']['matmul_precision'] == 'highest'
                                            and w['flags']['deterministic_algorithms'] is False for w in d['warm']),
     lambda d: d['warm'][3]['flags'].update(matmul_precision='medium')),
    ('B5', 'the 8-process certificate covered all 3256 actions once', lambda d: stage(d, 'cert8').get('complete') is True
     and stage(d, 'cert8').get('rows_done') == 3256 and len(stage(d, 'cert8').get('results', [])) == 8,
     lambda d: stage(d, 'cert8').update(rows_done=3255, complete=False)),
    ('B6', 'both formal passes covered all 3256 actions', lambda d: stage(d, 'formal').get('complete') is True and stage(d, 'formal_b').get('complete') is True,
     lambda d: stage(d, 'formal_b').update(complete=False)),
    ('B7', 'the same-card comparisons ran: formal repeat, strict determinism on vs off for both ledgers', lambda d: d['chain'].get('compare_rc') == '0'
     and {('formal_b_formal', 'formal_formal'), ('formal_det_formal', 'formal_formal'), ('cert8_det_certificate', 'cert8_certificate')}
     <= {(c['rows_under_test'], c.get('against')) for c in d['cmp']} | ({('formal_det_formal', 'formal_formal')} if stage(d, 'formal_det').get('errors') else set())
     | ({('cert8_det_certificate', 'cert8_certificate')} if stage(d, 'cert8_det').get('errors') else set())
     and all(c['comparable'] for c in d['cmp']),
     lambda d: d['cmp'][0].update(comparable=False)),
    ('B9', 'the two strict-determinism stages ran with the switch on, or recorded why they could not',
     lambda d: all(stage(d, k).get('strict') is True and ((stage(d, k).get('rows_done', 0) > 0
                   and all(r['flags'].get('deterministic_algorithms') is True for r in stage(d, k)['results'])) or stage(d, k).get('errors'))
                   for k in ('formal_det', 'cert8_det')),
     lambda d: [r['flags'].update(deterministic_algorithms=False) for r in stage(d, 'cert8_det').get('results', [])] or stage(d, 'cert8_det').update(errors=[], rows_done=0)),
    ('B8', 'GPU1 released at the end', lambda d: d['chain'].get('gpu1_released') is True, lambda d: d['chain'].update(gpu1_released=False)),
]


def main(argv):
    selftest = argv[:1] == ['--selftest']
    path = argv[-1]
    d = parse(path)
    txt = open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'^\{"kind": "all_warm".*$', txt, re.M)
    d['warm'] = json.loads(m.group(0))['warm'] if m else []
    if selftest:
        caught = 0
        for rid, text, ok, mut in ROWS:
            e = copy.deepcopy(d)
            mut(e)
            good = bool(ok(e))
            caught += not good
            print('%s %s' % ('CAUGHT' if not good else 'MISSED', rid))
        print('SELFTEST %s %d of %d' % ('PASS' if caught == len(ROWS) else 'FAIL', caught, len(ROWS)))
        return 0 if caught == len(ROWS) else 1
    fail = []
    for rid, text, ok, _ in ROWS:
        try:
            good = bool(ok(d))
        except Exception as exc:
            good = False
            text += ' error %r' % exc
        print('%s %s %s' % ('PASS' if good else 'FAIL', rid, text))
        fail += [] if good else [rid]
    s = d['summary']
    print('GPU_S %.1f BUILD_S_MAX %.1f' % (s.get('gpu_s', -1), max(s.get('build_s') or [-1])))
    for st in s.get('stages', []):
        parts = st.get('results') or []
        alloc = max([r.get('gpu_peak', {}).get('allocated', 0) for r in parts] or [0])
        print('STAGE %s strict %s workers %s rows %s end_to_end %s rows/s overlap %s rows/s skipped %s max_allocated %s errors %s'
              % (st['name'], st.get('strict'), st.get('workers'), st.get('rows_done'), st.get('end_to_end_rows_per_s'),
                 st.get('overlap_rows_per_s'), st.get('skipped'), alloc, st.get('errors')))
    for c in d['cmp']:
        print('CMP [%s] %s actions %s bitwise_equal %s top1_changes %s kept_set_changes %s max_abs %s'
              % (c.get('against'), c['pair'], c.get('actions'), c.get('bitwise_equal_actions'), c.get('top1_changes'), c.get('kept_set_changes'), c.get('max_abs_diff')))
    print('RESULT %s fail=%s' % ('PASS' if not fail else 'FAIL', fail))
    return 1 if fail else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
