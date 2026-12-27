"""08 identity and K5 to K8 only. Review all >0.1 mm excursions before disposition."""
import json
import sys
from pathlib import Path

CK = '0000000000000000000000000000000000000000000000000000000000000008'
N32, NALL = 18832, 2915
L1, L01 = 1e-3, 1e-4
NEED = ['gpu1_cert_off_s08', 'gpu1_formal_batch64_s08', 'gpu1_formal_off_s08', 'gpu1_formal_perm_s08', 'gpu1_future128_s08', 'gpu1_future1_s08', 'gpu1_originals_s08']
NEED = set(NEED)
def near(c, n):
    return c is not None and c['actions'] == n and c['max_xy_gap_m'] <= L1


def judge(res, cmp_):
    def job_ok(n, r):
        want_w = NALL if 'originals' in n else 32
        want_a = 3 * NALL if 'originals' in n else None if 'future' in n else N32
        return r['complete'] and r['written'] == want_w and r['missing'] == 0 and (want_a is None or r['actions'] == want_a) and r['checkpoint'] == CK and r['device'] == 'NVIDIA GeForce RTX 4090' and r['strict'] == ('strict' in n)
    out = {'K1 every job complete with the planned identity': NEED <= set(res) and all(job_ok(n, r) for n, r in res.items())}
    for k, names in (('K5 in-batch position and composition', ('K5',)), ('K6 batch size and packing', ('K6a', 'K6b'))):
        out[k + ' within 1 mm'] = all(cmp_.get(n) is not None and cmp_[n]['comparable'] and near(cmp_[n], N32) for n in names)
    o = cmp_.get('K7')
    out['K7 originals of all windows within 1 mm'] = o is not None and o['windows'] == NALL and all(near(c, NALL) for c in o['comparisons'].values()) and len(o['comparisons']) == 3
    out['K8 synthetic label fields change nothing'] = all(res.get(n, {}).get('future_pass') == 32 for n in ('gpu1_future128_s08', 'gpu1_future1_s08'))
    return out, {}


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
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
