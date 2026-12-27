"""Read-only diagnostic of the DenseTNT 乙 stop (research 11, 2026-12-25).  Prints counts only; writes nothing.

Run on 241 beside deep_02.py (72d391a8, imported for its file guard, canonical order and window_b).  The 乙 check of
deep_02 (full-menu bound minus representative bound <= covering radius) needs, per action, that the stored Top-1 error
(actions.jsonl `action_ade`) is the 30-frame error of the stream's Top-1 trajectory.  The T1 scorer (main.py reconcile)
stores per action `top1` and the six per-mode errors `mode_ade`, with action_ade = mode_ade[top1].  Without truth:
  topdiff  the stream's top index differs from the record's top1 for an action;
  intra    for two modes p, q of one action, |mode_ade[p] - mode_ade[q]| > 1000 * mean_t ||xy_p - xy_q|| + 1e-3 mm
           (the stream's six trajectories are not the ones the errors were computed on);
  selfcons action_ade differs from mode_ade[top1] (by more than 1e-8 mm);
  resolved the window's bound and unit checks pass when the record's top1 picks the trajectory instead of the stream top.
Windows: per seed, those the run flagged (viol > 0 or tight > 1.001 in out/<model>/chunk_*_of_8.tsv) and a control of
every 29th canonical window.  Models: DenseTNT (the stop) and NDPNet (same reader, no stop) as the positive control.
Must fail: in the first NDPNet control window, copying one mode's trajectory onto the mode whose stored error differs
most from it (in memory) must raise the intra count (distance 0, errors unequal).
usage: python -I -B deep_diag_01.py <run folder W>"""
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np

W = os.path.abspath(sys.argv[1])
DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
TOL, TIGHT = 1e-3, 1.001


def load_deep():
    p = os.path.join(W, 'deep_02.py')
    with open(p, 'rb') as f:
        b = f.read()
    assert hashlib.sha256(b).hexdigest() == DEEP_SHA, 'deep_02 digest'
    spec = importlib.util.spec_from_file_location('deep02', p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['deep02'] = mod
    spec.loader.exec_module(mod)
    return mod


D = load_deep()


def flagged(model):
    """per seed index j: set of z flagged by the run (viol > 0 or tight > 1.001)."""
    import csv
    out = [set(), set(), set()]
    od = os.path.join(W, 'out', model.lower())
    n = 0
    for k in range(8):
        with open(os.path.join(od, 'chunk_%d_of_8.tsv' % k), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                n += 1
                for j in range(3):
                    v, t = r['viol%d' % j], r['tight%d' % j]
                    if (v != 'NA' and float(v) > 0) or (t != 'NA' and float(t) > TIGHT):
                        out[j].add(int(r['z']))
    D.need(n == 5858, 'chunk rows')
    return out


def intra(xy, ma):
    """count of mode pairs whose stored error difference exceeds their trajectory distance."""
    bad = 0
    for p in range(6):
        for q in range(p + 1, 6):
            d = 1000.0 * float(np.sqrt(((xy[p] - xy[q]) ** 2).sum(-1)).mean())
            if abs(float(ma[p]) - float(ma[q])) > d + TOL:
                bad += 1
    return bad


def check_window(rows, d):
    keep = [x for x in rows if x[0][0] != 'O']
    rec = {tuple(a): i for i, a in enumerate(d['actions'])}
    D.need(all(tuple(x[0]) in rec for x in keep), 'keys')
    c = dict(actions=len(keep), topdiff=0, intra=0, selfcons=0)
    P_str, P_rec, e, kinds = [], [], [], []
    for x in keep:
        i = rec[tuple(x[0])]
        xy, top = np.asarray(x[1], dtype=np.float64), int(x[3])
        t1 = int(d['top1'][i])
        ma = d['mode_ade'][i]
        c['topdiff'] += int(top != t1)
        c['intra'] += int(intra(xy, ma) > 0)
        c['selfcons'] += int(abs(float(ma[t1]) - float(d['action_ade'][i])) > 1e-8)
        P_str.append(xy[top])
        P_rec.append(xy[t1])
        e.append(float(d['action_ade'][i]))
        kinds.append(x[0][0])
    b_str = D.window_b(np.stack(P_str), np.array(e), kinds)
    b_rec = D.window_b(np.stack(P_rec), np.array(e), kinds)
    bad = lambda b: b['viol'] > 0 or (np.isfinite(b['tight']) and b['tight'] > TIGHT)
    c['flag_stream'] = int(bad(b_str))
    c['flag_record_top1'] = int(bad(b_rec))
    return c


def main():
    cfg = dict(D.CFG)
    opened = D.guard(os.path.join(W, 'out'), cfg)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/__deep_probe_not_named__'):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', flush=True)
    canon = D.canonical(cfg)
    if cfg['T1_CODE'] not in sys.path:
        sys.path.insert(0, cfg['T1_CODE'])
    import r9_input as A
    menu = A.roster(A.H / 'inputs/windows.jsonl', A.H / 'inputs/indexes/cache/WINDOWS.jsonl', A.H / 'k31_a.jsonl', True)[0]
    control = set(range(0, len(canon), 29))
    mustfail_done = False
    for model in ('NDPNet', 'DenseTNT'):
        flags = flagged(model)
        root = cfg['NDP_ROOT'] if model == 'NDPNet' else cfg['DT_ROOT']
        for j, seed in enumerate(D.SEEDS):
            st, _ = A.real_stream(model, int(seed))
            want = flags[j] | control
            tot = {g: dict(windows=0, actions=0, topdiff=0, intra=0, selfcons=0, w_topdiff=0, w_intra=0,
                           flag_stream=0, flag_record_top1=0) for g in ('flagged', 'control')}
            fields_ok = True
            with open(os.path.join(root, 'restricted', seed, 'actions.jsonl'), 'rb') as f:
                for z, line in enumerate(f):
                    if z not in want:
                        continue
                    d = json.loads(line)
                    D.need(d['id'] == canon[z], 'order')
                    if 'top1' not in d or 'mode_ade' not in d:
                        fields_ok = False
                        break
                    rows = st.window(menu[d['id']])
                    if (not mustfail_done and model == 'NDPNet' and z in control
                            and len([x for x in rows if x[0][0] != 'O']) > 1):
                        x0 = [x for x in rows if x[0][0] != 'O'][1]
                        xy = np.array(x0[1], dtype=np.float64)
                        i0 = {tuple(a): i for i, a in enumerate(d['actions'])}[tuple(x0[0])]
                        ma = d['mode_ade'][i0]
                        clean = intra(xy, ma)
                        p, q = max(((p, q) for p in range(6) for q in range(p + 1, 6)),
                                   key=lambda t: abs(float(ma[t[0]]) - float(ma[t[1]])))
                        gap = abs(float(ma[p]) - float(ma[q]))
                        xy[p] = xy[q]
                        after = intra(xy, ma)
                        print('DIAG_MUSTFAIL intra_clean=%d intra_after_copy=%d error_gap_over_tol=%s detected=%s' % (
                            clean, after, 'yes' if gap > TOL else 'no', 'yes' if after > clean else 'no'), flush=True)
                        mustfail_done = True
                    c = check_window(rows, d)
                    for g in (['flagged'] if z in flags[j] else []) + (['control'] if z in control else []):
                        t = tot[g]
                        t['windows'] += 1
                        for k in ('actions', 'topdiff', 'intra', 'selfcons', 'flag_stream', 'flag_record_top1'):
                            t[k] += c[k]
                        t['w_topdiff'] += int(c['topdiff'] > 0)
                        t['w_intra'] += int(c['intra'] > 0)
            if not fields_ok:
                print('DIAG %s %s fields top1/mode_ade missing' % (model, seed), flush=True)
                continue
            for g in ('flagged', 'control'):
                t = tot[g]
                print('DIAG %s %s %s listed=%d windows=%d actions=%d topdiff=%d intra=%d selfcons=%d windows_topdiff=%d '
                      'windows_intra=%d flag_with_stream_top=%d flag_with_record_top1=%d' % (
                          model, seed, g, len(flags[j]) if g == 'flagged' else len(control), t['windows'], t['actions'],
                          t['topdiff'], t['intra'], t['selfcons'], t['w_topdiff'], t['w_intra'], t['flag_stream'],
                          t['flag_record_top1']), flush=True)
    print('OPEN_CHECK opened=%d truth_word_paths=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in D.TRUTH_WORDS))), flush=True)
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except D.Stop as e:
        print('STOP', str(e)[:300], flush=True)
        sys.exit(4)
    except Exception as e:
        print('ERROR', type(e).__name__, str(e)[:200], flush=True)
        sys.exit(1)
