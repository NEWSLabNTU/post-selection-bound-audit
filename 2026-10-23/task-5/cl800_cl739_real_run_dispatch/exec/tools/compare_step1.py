"""CL800 step 1 comparer (own check): reads the saved stdout of remote/s800_step1_readonly.sh and compares every
observed value with an expected value computed here from the raw local files (nothing typed by hand):
  item 1  HEADER.json SHA and slices[].header_sha256  <- the unlock (C12)
  item 2  14 CL231 reference files                      <- T5\\cl231_policy_stage_real_run\\results\\runs\\own\\ (hashed here)
  item 3  object_ids_cache.json                         <- SSH #3259 stdout line 46 (C23); PUSH63_DONE.md <- C21 retention_gate_sha
          features dir present
  item 4  real_v13 absent, python present
  item 5  avail >= 10e9 bytes, no MPS, no own cl162.run_planted / cl162.driver_planted / s07_watchdog process
run(text, exp) returns the list of failures; expected(T5) builds exp.
usage: python -I -B compare_step1.py T5_ROOT SSH_STDOUT"""
import hashlib
import json
import os
import sys

MIN_AVAIL = 10 * 10 ** 9     # basis: 70 groups x ~59 MB (WALK_PLANTED_SIGNAL_20261128, C16) ~ 4.1 GB + the 5 GB stop line
REF = ['actions/G_direct_s20261006.csv', 'actions/G_direct_s20261007.csv', 'actions/G_direct_s20261008.csv',
       'actions/P_del_s20261006.csv', 'actions/P_del_s20261007.csv', 'actions/P_del_s20261008.csv',
       'selection/G_direct_s20261006.json', 'selection/G_direct_s20261007.json', 'selection/G_direct_s20261008.json',
       'selection/P_del_s20261006.json', 'selection/P_del_s20261007.json', 'selection/P_del_s20261008.json',
       'report_P7.json', 'report_P8.json']


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def expected(T5):
    u = json.load(open(os.path.join(T5, 'cl800_cl739_real_run_dispatch', 'UNLOCK_CL739_PLANTED_v1.json'), encoding='utf-8'))
    own = os.path.join(T5, 'cl231_policy_stage_real_run', 'results', 'runs', 'own')
    l46 = open(os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '3259_10.4.42.241', 'stdout.txt'),
               encoding='utf-8').read().splitlines()[45].split()
    assert l46[1] == 'inputs/object_ids_cache.json', l46
    cfg = json.load(open(os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'remote', 'driver_rehearsal_r3.json'),
                         encoding='utf-8'))
    return {'header': u['label_header_sha256'], 'slices': u['slice_header_sha256'],
            'ref': {f: sha(os.path.join(own, f.replace('/', os.sep))) for f in REF},
            'object_ids': l46[0], 'retention_gate': cfg['retention_gate_sha']}


def run(text, exp):
    fails = []
    rows = {}
    item2 = {}
    for ln in text.splitlines():
        if ln.startswith('ITEM2 '):
            h, f = ln[6:].split(None, 1)
            item2[f.strip()] = item2.get(f.strip(), []) + [h]
        elif ln.startswith('ITEM'):
            k, _, v = ln.partition(' ')
            rows.setdefault(k, []).append(v.strip())

    def one(k):
        v = rows.get(k, [])
        return v[0] if len(v) == 1 else ('<%d lines>' % len(v))

    def chk(name, obs, exp_):
        ok = obs == exp_
        print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp_, 'PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(name)

    chk('item1_header_sha', one('ITEM1_header_sha'), exp['header'])
    try:
        sl = json.loads(one('ITEM1_slice_header_sha'))
    except ValueError:
        sl = one('ITEM1_slice_header_sha')
    chk('item1_slice_header_sha', sl, exp['slices'])
    chk('item2_file_set', sorted(item2), sorted(exp['ref']))
    for f in REF:
        chk('item2 %s' % f, item2.get(f, ['<missing>']) if len(item2.get(f, [])) != 1 else item2[f][0], exp['ref'][f])
    chk('item3_object_ids', one('ITEM3_object_ids'), exp['object_ids'])
    chk('item3_retention_gate', one('ITEM3_retention_gate'), exp['retention_gate'])
    chk('item3_features_dir', one('ITEM3_features_dir'), 'present')
    chk('item4_real_v13', one('ITEM4_real_v13'), 'absent')
    chk('item4_python', one('ITEM4_python'), 'present')
    av = one('ITEM5_avail_bytes')
    chk('item5_avail_bytes>=%d' % MIN_AVAIL, av.isdigit() and int(av) >= MIN_AVAIL, True)
    chk('item5_mps', one('ITEM5_mps'), '0')
    chk('item5_own_cl739_processes', one('ITEM5_own_cl739_processes'), '0')
    chk('end_marker', '=== end' in text, True)
    return fails


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    T5, so = sys.argv[1:3]
    fails = run(open(so, encoding='utf-8').read(), expected(T5))
    print('RESULT=%s' % ('PASS' if not fails else 'FAIL'))
    sys.exit(1 if fails else 0)
