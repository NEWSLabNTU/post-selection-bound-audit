"""CL966 segment A: the synthetic table has the same array shapes and dtypes as the real table recorded by CL231, and
carries the synthetic marker.  Reads the fetched synth_table/HEADER.json and CL231 CONFIG.json label_header (both
label-free metadata).  Must-fail case: a header with D's last dimension changed by one is refused.
usage: python -I -B check_synth_shapes.py SYNTH_HEADER.json CL231_CONFIG.json OUT.txt
"""
import copy
import json
import sys

MARK = 'CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER'


def same(h, cfg):
    det = []
    for k, v in cfg['label_header']['arrays'].items():
        s = h['arrays'].get(k)
        if s is None:
            det.append('%s missing' % k)
            continue
        if list(s['shape']) != list(v['shape']) or s['dtype'] != v['dtype']:
            det.append('%s %s/%s vs CL231 %s/%s' % (k, s['shape'], s['dtype'], v['shape'], v['dtype']))
    if h.get('synthetic') is not True or h.get('synthetic_marker') != MARK:
        det.append('synthetic marker absent')
    return not det, det


def main(a):
    with open(a[1], encoding='utf-8') as f:
        h = json.load(f)
    with open(a[2], encoding='utf-8') as f:
        cfg = json.load(f)
    L = []
    ok, det = same(h, cfg)
    L.append('%s synthetic table shapes/dtypes equal CL231 label_header, marker present | observed: %s | expected: %s'
             % ('OK  ' if ok else 'FAIL', det or {k: (v['shape'], v['dtype']) for k, v in h['arrays'].items()},
                {k: (v['shape'], v['dtype']) for k, v in cfg['label_header']['arrays'].items()}))
    m = copy.deepcopy(h)
    m['arrays']['D']['shape'][-1] += 1
    okm, detm = same(m, cfg)
    L.append('%s must-fail: D last dimension +1 is refused | observed: %s | expected: refused'
             % ('OK  ' if not okm else 'FAIL', detm))
    with open(a[3], 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    return 0 if ok and not okm else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
