"""CL966 supplement 02 step 2 verdict (local, read-only): the s10 hashes from 241 against P10_B_INPUTS.tsv (items not
involving the real table), the 241 unlock file against the local copy, and report_P7.json against the local copy.
Reuses p10_check from verdict_a.py unchanged.  Exit 1 on any FAIL.
usage: python -I -B precheck_b.py S10.out P10.tsv CL231_RESULTS BUNDLE_SHA LOCAL_UNLOCK OUT.txt
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verdict_a import p10_check, sha_list  # noqa: E402

L = []


def chk(name, ok, observed, expected):
    L.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def fsha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(a):
    obs = {}
    with open(a[1], encoding='utf-8') as f:
        for line in f.read().replace('\r', '').splitlines():
            p = line.split()
            if len(p) == 2 and len(p[0]) == 64 and p[1].startswith('/'):
                obs[p[1]] = p[0]
    with open(a[2], newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    runs = sha_list(os.path.join(a[3], 'logs', 'runs_sha256.txt'))
    bundle = sha_list(a[4])
    ok, det = p10_check(rows, obs, runs, bundle)
    nyes = sum(1 for r in rows if r['check_in_A'].startswith('yes'))
    chk('P10 items not involving the real table re-checked on 241 before launch', ok, det or 'no discrepancies',
        '%d check_in_A=yes items equal expected' % nyes)
    u241 = obs.get('/home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json')
    ul = fsha(a[5])
    chk('unlock file on 241 == local copy', u241 == ul, u241, ul)
    p241 = obs.get('/home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json')
    pl = fsha(os.path.join(a[3], 'runs', 'own', 'report_P7.json'))
    chk('report_P7.json on 241 == local copy', p241 == pl, p241, pl)
    with open(a[6], 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))
    return 1 if any(l.startswith('FAIL') for l in L) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
