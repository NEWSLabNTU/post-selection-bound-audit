"""CL772 supplement 02 section 2: rows R2, R3 and R4 for the rebuild of seed 20261008 on a card with no other process.

R2  per listed window, the rebuilt shard against the stored shard of b/s20261008/ledger, array by array, bitwise (dtype, shape and
    bytes): traj, probs, top1, a_type, o_slot, i_index. Different: the largest |difference| of traj and probs, the action holding
    it, and the number of actions whose Top-1 differs. Outcome per dispatch section 2: (a) all 28 the same; (b) both control
    windows the same and a co-tenancy window different; (c) a control window different.
R3  the process log of the rebuild (lines "<iso time> <bus> <pid> <user>"; one line per compute process on the used card per
    sample, and "<iso time> <bus> none" when there is none) is void when any sample shows a pid on the used card that is not one of
    this run's pids.
R4  the rebuilt ledger's header equals the stored batch-1 header in version, tools_sha256, cache_header_sha256, split, model,
    batch_size and store.
Reads only the two ledger dirs (deployed ledger.load_shard, SHA-verified), LIST.txt and the process log. Writes one new JSON.
usage: python -B cl715_s02_compare.py --stored DIR --rebuilt DIR --list LIST.txt --controls ID1,ID2 --proc-log LOG --own-pids P1,P2
                                      --bus BUS --out NEW.json
       python -B cl715_s02_compare.py --selftest NEW.json
"""
import argparse
import os
import sys

import numpy as np

import cl715_lib as X

ARRAYS = ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')
HEADER_KEYS = ('version', 'tools_sha256', 'cache_header_sha256', 'split', 'model', 'batch_size', 'store')


def bitwise_equal(a, b):
    a, b = np.asarray(a), np.asarray(b)
    return bool(a.dtype == b.dtype and a.shape == b.shape and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes())


def compare_window(sa, ra):
    """sa, ra: shard arrays (stored, rebuilt). Returns dict(same, arrays, max_traj, max_probs, action_at_max, top1_diff)."""
    eq = {k: bitwise_equal(sa[k], ra[k]) for k in ARRAYS}
    out = {'same': all(eq.values()), 'arrays_equal': eq}
    if not out['same'] and np.asarray(sa['traj']).shape == np.asarray(ra['traj']).shape:
        d = np.abs(np.asarray(sa['traj'], dtype=np.float64) - np.asarray(ra['traj'], dtype=np.float64))
        per_action = d.reshape(d.shape[0], -1).max(axis=1) if d.size else np.zeros(0)
        out['max_traj_m'] = float(per_action.max()) if per_action.size else 0.0
        out['action_at_max_traj'] = int(np.argmax(per_action)) if per_action.size else None
        dp = np.abs(np.asarray(sa['probs'], dtype=np.float64) - np.asarray(ra['probs'], dtype=np.float64))
        out['max_probs'] = float(dp.max()) if dp.size else 0.0
        out['top1_different'] = int(np.sum(np.asarray(sa['top1']) != np.asarray(ra['top1'])))
    return out


def proc_log_void(lines, bus, own_pids):
    """True when any sample line on the used bus names a pid that is not this run's."""
    own = set(str(p) for p in own_pids)
    foreign = []
    samples = 0
    for line in lines:
        f = line.split()
        if len(f) < 3 or f[1] != bus:
            continue
        samples += 1
        if f[2] != 'none' and f[2] not in own:
            foreign.append(line.strip())
    return {'void': bool(foreign), 'foreign': foreign[:20], 'n_foreign': len(foreign), 'samples': samples}


def outcome(per_window, controls):
    ctrl_same = all(per_window[w]['same'] for w in controls)
    other_same = all(r['same'] for w, r in per_window.items() if w not in controls)
    if ctrl_same and other_same:
        return 'a'
    if ctrl_same:
        return 'b'
    return 'c'


def run(a):
    from cl131 import ledger as L
    from cl131.common import load_json
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    ids = [l.strip() for l in open(a.list, encoding='utf-8') if l.strip()]
    controls = a.controls.split(',')
    srows, rrows = L._ledger_rows(a.stored), L._ledger_rows(a.rebuilt)
    missing = [w for w in ids if w not in rrows or w not in srows]
    extra = sorted(set(rrows) - set(ids))
    sh, rh = load_json(os.path.join(a.stored, 'HEADER.json')), load_json(os.path.join(a.rebuilt, 'HEADER.json'))
    hdr = {k: (sh.get(k) == rh.get(k)) for k in HEADER_KEYS}
    per = {}
    for w in ids:
        if w in missing:
            continue
        sa, _ = L.load_shard(a.stored, srows[w])
        ra, _ = L.load_shard(a.rebuilt, rrows[w])
        per[w] = compare_window(sa, ra)
        per[w]['n_actions'] = int(len(sa['a_type']))
    log = proc_log_void(open(a.proc_log, encoding='utf-8').read().splitlines(), a.bus, a.own_pids.split(','))
    res = {'windows_listed': len(ids), 'missing_in_rebuilt_or_stored': missing, 'extra_in_rebuilt': extra,
           'R4_header_equal': hdr, 'R4_all_equal': all(hdr.values()), 'R3_proc_log': log,
           'same': sum(1 for r in per.values() if r['same']), 'different': sum(1 for r in per.values() if not r['same']),
           'controls': {w: per.get(w, {}).get('same') for w in controls}, 'per_window': per,
           'outcome': None if missing else outcome(per, controls)}
    X.write_new(a.out, X.canonical(res) + '\n')
    print(X.canonical({k: res[k] for k in ('windows_listed', 'same', 'different', 'controls', 'outcome', 'R4_all_equal')}),
          X.canonical(log))
    return 0


def selftest(out):
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    rng = np.random.default_rng(772)
    n = 50
    sa = {'traj': rng.normal(0, 20, (n, 6, 30, 2)).astype(np.float32), 'probs': rng.dirichlet(np.ones(6), n).astype(np.float32),
          'a_type': np.full(n, 2, np.int8), 'o_slot': np.arange(n, dtype=np.int16), 'i_index': np.arange(n, dtype=np.int16)}
    sa['top1'] = X.top1(sa['probs'])
    copy = {k: np.array(v, copy=True) for k, v in sa.items()}
    checks = {'S1_identical_same': compare_window(sa, copy)['same']}
    flip = {k: np.array(v, copy=True) for k, v in sa.items()}
    v = flip['traj'][17, 3, 29, 1]
    flip['traj'][17, 3, 29, 1] = np.nextafter(v, np.float32(np.inf), dtype=np.float32)
    r = compare_window(sa, flip)
    checks['S2_last_bit_flip_different'] = bool(not r['same'] and r['arrays_equal']['traj'] is False and r['action_at_max_traj'] == 17
                                                and 0 < r['max_traj_m'] < 1e-5 and r['top1_different'] == 0)
    pflip = {k: np.array(v, copy=True) for k, v in sa.items()}
    pv = pflip['probs'][3, 0]
    pflip['probs'][3, 0] = np.nextafter(pv, np.float32(1), dtype=np.float32)
    checks['S3_probs_bit_flip_different'] = bool(not compare_window(sa, pflip)['same'])
    log_ok = ['2026-11-29T22:00:00 00000000:02:00.0 none', '2026-11-29T22:00:05 00000000:02:00.0 111 thsxw',
              '2026-11-29T22:00:05 00000000:04:00.0 999 other']
    log_bad = log_ok + ['2026-11-29T22:00:10 00000000:02:00.0 555 waynech+']
    checks['S4_own_and_other_card_not_void'] = not proc_log_void(log_ok, '00000000:02:00.0', ['111'])['void']
    checks['S5_foreign_pid_void'] = proc_log_void(log_bad, '00000000:02:00.0', ['111'])['void']
    per = {'c1': {'same': True}, 'c2': {'same': True}, 'x': {'same': True}}
    checks['S6_outcomes'] = bool(outcome(per, ['c1', 'c2']) == 'a' and outcome(dict(per, x={'same': False}), ['c1', 'c2']) == 'b'
                                 and outcome(dict(per, c2={'same': False}), ['c1', 'c2']) == 'c')
    checks['ALL_PASS'] = all(bool(v) for v in checks.values())
    X.write_new(out, X.canonical({k: bool(v) for k, v in checks.items()}) + '\n')
    print(X.canonical({k: bool(v) for k, v in checks.items()}))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--stored', '--rebuilt', '--list', '--controls', '--proc-log', '--own-pids', '--bus', '--out', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
