#!/usr/bin/env python3
"""CL680 P1 (+ unlisted U1): the MTR batch's sample-key set equals the Wayformer batch's successful file list.

P1: keys of the MTR file_list.pkl == keys of the Wayformer file_list.pkl (count and key by key).  The Wayformer file
list is SHA-checked against the value given on the command line (taken by script from the saved 243 receipt and
prefix-checked against REPORT_CL447_FINAL20 line 784).
U1: for every common key, (scenario_id, center_objects_id) in the MTR 0.h5 equals the Wayformer 0.h5.
--subset (smoke rehearsal only): MTR keys must be a subset of the Wayformer keys; reported as SUBSET, never as P1.
Self-test: the same comparison on in-memory copies of the MTR key list with one key deleted and one key changed must
report a mismatch each.  Prints counts and key names only.
usage: python -B p1_keys.py MTR_PRODUCT_DIR WF_PRODUCT_DIR WF_FILE_LIST_SHA [--subset]
"""
import hashlib
import pickle
import sys
from pathlib import Path


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def compare(mtr_keys, wf_keys):
    m, w = set(mtr_keys), set(wf_keys)
    return {'mtr_count': len(mtr_keys), 'wf_count': len(wf_keys), 'mtr_unique': len(m), 'wf_unique': len(w),
            'only_mtr': sorted(m - w), 'only_wf': sorted(w - m)}


def equal(r):
    return r['mtr_count'] == r['wf_count'] == r['mtr_unique'] == r['wf_unique'] and not r['only_mtr'] and not r['only_wf']


def main(argv):
    mtr_dir, wf_dir, wf_sha = Path(argv[1]), Path(argv[2]), argv[3]
    subset = '--subset' in argv
    got = sha_file(wf_dir / 'file_list.pkl')
    print('WF_FILE_LIST_SHA observed %s expected %s %s' % (got, wf_sha, 'MATCH' if got == wf_sha else 'MISMATCH'))
    if got != wf_sha:
        return 1
    mtr = pickle.loads((mtr_dir / 'file_list.pkl').read_bytes())
    wf = pickle.loads((wf_dir / 'file_list.pkl').read_bytes())
    mk, wk = list(mtr), list(wf)
    r = compare(mk, wk)
    print('P1_COUNTS mtr=%d wf=%d mtr_unique=%d wf_unique=%d only_mtr=%d only_wf=%d' % (
        r['mtr_count'], r['wf_count'], r['mtr_unique'], r['wf_unique'], len(r['only_mtr']), len(r['only_wf'])))
    print('P1_ONLY_MTR_HEAD', r['only_mtr'][:20])
    print('P1_ONLY_WF_HEAD', r['only_wf'][:20])
    if subset:
        status = 'PASS' if not r['only_mtr'] and r['mtr_count'] == r['mtr_unique'] else 'FAIL'
        print('SUBSET', status, '(smoke rehearsal; not P1)')
    else:
        status = 'PASS' if equal(r) else 'FAIL'
        print('P1', status)
    # self-test on in-memory copies
    dropped = mk[:-1]
    changed = mk[:-1] + [mk[-1] + '_x']
    t1 = compare(dropped, mk)
    t2 = compare(changed, mk)
    ok = (not equal(t1)) and (not equal(t2)) and equal(compare(mk, list(mk)))
    print('P1_SELFTEST identity=%s drop_one=%s change_one=%s -> %s' % (
        equal(compare(mk, list(mk))), 'MISMATCH' if not equal(t1) else 'EQUAL', 'MISMATCH' if not equal(t2) else 'EQUAL',
        'OK' if ok else 'BAD'))
    # U1: same object behind each common key
    import h5py
    common = sorted(set(mk) & set(wk))
    bad = 0
    with h5py.File(mtr_dir / '0.h5', 'r') as hm, h5py.File(wf_dir / '0.h5', 'r') as hw:
        for k in common:
            a = (hm[k]['scenario_id'][()], hm[k]['center_objects_id'][()])
            b = (hw[k]['scenario_id'][()], hw[k]['center_objects_id'][()])
            if a != b:
                bad += 1
                if bad <= 10:
                    print('U1_DIFF', k)
    print('U1 common=%d pair_mismatch=%d %s' % (len(common), bad, 'PASS' if bad == 0 and common else 'FAIL'))
    return 0 if status == 'PASS' and ok and bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
