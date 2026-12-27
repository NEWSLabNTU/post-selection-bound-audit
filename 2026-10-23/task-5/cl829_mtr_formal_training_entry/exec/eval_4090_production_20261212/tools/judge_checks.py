"""Judge the 4090 checks from a read-back text (lines 'RESULT {...}' of the jobs and 'CMP {...}' of the comparisons) against
ACCEPTANCE_PLAN_4090_CHECKS.md.  usage: python -B judge_checks.py READBACK.txt [--selftest]   K4 is reported as open until the GPU0 set ran."""
import copy
import json
import sys
from pathlib import Path

CK = 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb'
N32, NALL = 18832, 2915
L1, L01 = 1e-3, 1e-4
NEED = {'gpu1_future128_s06', 'gpu1_formal_off_s06', 'gpu1_formal_strict_s06', 'gpu1_cert_off_s06', 'gpu1_cert_strict_s06', 'gpu1_formal_off_b_s06', 'gpu1_formal_perm_s06',
        'gpu1_formal_batch64_s06', 'gpu1_cert_off_b_s06', 'gpu1_future1_s06', 'gpu1_originals_s06'}


def equal(c):
    return c is not None and c['comparable'] and c['actions'] == N32 and c['windows'] == 32 and c['bitwise_equal_actions'] == c['actions']


def near(c, n):
    return c is not None and c['actions'] == n and c['max_xy_gap_m'] <= L1


def judge(res, cmp_):
    def job_ok(n, r):
        want_w = NALL if 'originals' in n else 32
        want_a = 3 * NALL if 'originals' in n else None if 'future' in n else N32
        return r['complete'] and r['written'] == want_w and r['missing'] == 0 and (want_a is None or r['actions'] == want_a) and r['checkpoint'] == CK and r['device'] == 'NVIDIA GeForce RTX 4090' and r['strict'] == ('strict' in n)
    out = {'K1 every job complete with the planned identity': NEED <= set(res) and all(job_ok(n, r) for n, r in res.items())}
    out['K2 repeated forward bitwise equal'] = equal(cmp_.get('K2f')) and equal(cmp_.get('K2c'))
    k3 = [cmp_.get('K3f'), cmp_.get('K3c')]
    comparable = lambda cs: all(c is not None and c['comparable'] and c['actions'] == N32 for c in cs)
    out['K3 strict on/off measured for both ledgers'] = comparable(k3)
    for k, names in (('K5 in-batch position and composition', ('K5',)), ('K6 batch size and packing', ('K6a', 'K6b'))):
        out[k + ' within 1 mm'] = all(cmp_.get(n) is not None and cmp_[n]['comparable'] and near(cmp_[n], N32) for n in names)
    o = cmp_.get('K7')
    out['K7 originals of all windows within 1 mm'] = o is not None and o['windows'] == NALL and all(near(c, NALL) for c in o['comparisons'].values()) and len(o['comparisons']) == 3
    out['K8 synthetic label fields change nothing'] = all(res.get(n, {}).get('future_pass') == 32 for n in ('gpu1_future128_s06', 'gpu1_future1_s06'))
    verdict = {'strict determinism for all three seeds': ('off' if all(equal(c) for c in k3) else 'ON') if comparable(k3) else 'unknown'}
    k4 = [cmp_.get('K4f'), cmp_.get('K4c')]
    verdict['one seed may be split over both cards'] = ('yes' if all(equal(c) for c in k4) else 'NO') if comparable(k4) else 'open (GPU0 not free yet)'
    return out, verdict


def parse(text):
    res, cmp_, heads = {}, {}, {}
    for line in text.splitlines():
        if line.startswith('RESULT {'):
            d = json.loads(line[7:])
            res[d['job']] = d
        elif line.startswith('CMP {'):
            d = json.loads(line[4:])
            cmp_[d['pair']] = d
        elif line.startswith('HEAD {'):
            d = json.loads(line[5:])
            heads[d['job']] = d
    for n, r in res.items():
        h = heads.get(n, {})
        r.update(checkpoint=h.get('checkpoint_sha256'), device=h.get('device_name'), strict=h.get('strict'))
    return res, cmp_


def main():
    res, cmp_ = parse(Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace'))
    out, verdict = judge(res, cmp_)
    for k, v in out.items():
        print('PASS' if v else 'FAIL', k)
    for k, v in verdict.items():
        print('VERDICT', k, '=', v)
    for n, r in sorted(res.items()):
        print('JOB %s actions %d seconds %s since_go %s rows/s %.1f peak_GiB %s MB %d' % (n, r['actions'], r['seconds'], r['since_go_s'], r['actions'] / r['since_go_s'], '/'.join('%.1f' % (e['peak_reserved'] / 2 ** 30) for e in r['workers'][:3]), r['bytes'] // 10 ** 6))
    for n, c in sorted(cmp_.items()):
        for tag, d in ([('', c)] if 'comparisons' not in c else c['comparisons'].items()):
            print('PAIR %s %s equal %d/%d maxgap_m %.3g max_abs traj %.3g probs %.3g top1 %d keptset %d >0.1mm %d >1mm %d' % (
                n, tag, d['bitwise_equal_actions'], d['actions'], d['max_xy_gap_m'], d['max_abs']['traj'], d['max_abs']['probs'], d['top1_changes'], d['kept_set_changes'], d['above_0.1mm'], d['above_1mm']))
    ok = all(out.values())
    if '--selftest' in sys.argv:
        one = lambda n: lambda r, c: c[n].update(bitwise_equal_actions=c[n]['actions'] - 1)
        far = lambda n: lambda r, c: c[n].update(max_xy_gap_m=0.002)
        bad = [('K1', lambda r, c: r['gpu1_cert_off_s06'].update(written=31)), ('K1', lambda r, c: r['gpu1_cert_strict_s06'].update(strict=False)), ('K1', lambda r, c: r['gpu1_formal_off_s06'].update(checkpoint='0')),
               ('K1', lambda r, c: r.pop('gpu1_originals_s06')), ('K2', one('K2f')), ('K2', one('K2c')), ('K3', lambda r, c: c.pop('K3c')), ('K5', far('K5')), ('K6', far('K6a')), ('K6', far('K6b')),
               ('K7', lambda r, c: c['K7']['comparisons']['alone_vs_last_in_batch'].update(max_xy_gap_m=0.002)), ('K8', lambda r, c: r['gpu1_future1_s06'].update(future_pass=31))]
        hit = 0
        for name, f in bad:
            r2, c2 = copy.deepcopy(res), copy.deepcopy(cmp_)
            f(r2, c2)
            hit += any(k.startswith(name) and not v for k, v in judge(r2, c2)[0].items())
        flips = 0
        eq = lambda c: c.update(bitwise_equal_actions=c['actions'])
        for names, key, good, worse in ((('K3f', 'K3c'), 'strict determinism for all three seeds', 'off', 'ON'), (('K4f', 'K4c'), 'one seed may be split over both cards', 'yes', 'NO')):
            c2 = copy.deepcopy(cmp_)
            for n in names:
                c2.setdefault(n, copy.deepcopy(cmp_['K3f']))
                eq(c2[n])
            flips += judge(res, c2)[1][key] == good
            for n in names:
                c3 = copy.deepcopy(c2)
                one(n)(res, c3)
                flips += judge(res, c3)[1][key] == worse
        print('SELFTEST rows %d/%d verdicts %d/6' % (hit, len(bad), flips))
        ok = ok and hit == len(bad) and flips == 6
    print('RESULT: ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
