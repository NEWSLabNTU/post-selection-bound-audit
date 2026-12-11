from collections import Counter
import numpy as np
from fixture import A
def assert_success(C, base, report, receipts, run, HERE):
    C.eq('actual role counts', dict(Counter((r['role'][0] for r in receipts))), {'A': 3, 'B': 6, 'C': 6})
    C.eq('each role opened, closed, logged once', [(r['opens'], r['closes'], r['status']) for r in receipts], [(1, 1, 'completed')] * 15)
    for r in receipts:
        n = 6 if r['role'][0] == 'A' else 7
        C.eq(r['role'] + ' actual unique calls', (r['gets'], r['unique_windows']), (n, n))
    events = (base / 'events.txt').read_text().splitlines()
    C.eq('first handle only and no postprocess access', (events.count('open'), events.count('identity'), events.count('close')), (15, 1, 15))
    C.eq('A eight draws per positive window, L0 no A get', Counter((x for x in events if x.startswith('draw'))), Counter({'draw w' + str(i): 24 for i in range(6)}))
    C.eq('B/C all windows once; A skips L0', Counter((x for x in events if x.startswith('get'))), Counter({'get w' + str(i): 15 if i < 6 else 12 for i in range(7)}))
    C.eq('postprocessing zero gets after final close', [x for x in events[1 + max((i for (i, e) in enumerate(events) if e == 'close')):] if x.startswith(('open', 'get'))], [])
    C.eq('expected search rule and paper text', report['search_rule'], ('N1-1', ['N1']))
    C.eq('expected retest rule', report['retest_rule'], ('N2-3', None))
    published = (HERE / 'authority/SPEC_CL286_AMENDMENT_01_v1_0.md').read_text(encoding='utf-8')
    literals = [l[2:] for l in published.splitlines() if l.startswith('> ')]
    C.eq('approved paper literal identities', [A.HIGH, A.QUALIFICATION, A.LOW, A.NEG_S, A.NEG_PRIME, A.RETAIN_80, A.RETAIN_HALF, A.NEAR_ZERO], literals)
    body = (run / 'REPORT_CL286.md').read_text(encoding='utf-8')
    C.true('exact paper sentences each occur once', body.count(literals[0].replace('[single-object / all-object]', 'single-object')) == 1 and body.count(literals[6]) == 1)
    for s in A.SEEDS:
        C.eq('companion N1b point/band ' + s, (report['search'][s]['N1b']['0.1']['rho']['point'], report['search'][s]['N1b']['0.1']['rho']['band']), (0.125, (0.125, 0.125)))
        for e in A.EPS:
            entry = report['retest'][s][str(e)]
            for (field, value) in [('T′', 0.25), ('R', 0.75), ('S′', 2 / 3), ('H̄′/H̄', 0.5)] + ([('T', 0.375), ('S', 0.6)] if e == 0.1 else []):
                C.true(f'{s}/{e}/{field} hand oracle', abs(entry[field]['point'] - value) < 1e-12, str(entry[field]))
                if field != 'H̄′/H̄':
                    C.true(f'{s}/{e}/{field} endpoints', np.allclose(entry[field]['band'], [value, value], rtol=0, atol=1e-12))
            d = base / 'data/N2' / s / str(A.EPS.index(e))
            C.true('successful wrapper promotion ' + str(d.name), (d / 'out/WRAPPER_VALUES.json').is_file() and (d / 'out/window_cross.csv').read_bytes() == (d / 'staging/window_cross.csv').read_bytes())
    C.eq('aggregate report has no star arrays', '"star"' in body, False)
