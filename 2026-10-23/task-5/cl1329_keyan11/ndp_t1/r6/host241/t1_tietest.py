"""NDPNet T1 rejoin: checks on 241 before the real private tables (research 11, 2026-12-25).
Order: owner ruling 12-25 10:24 ("在无并列的造数根上对一次：改后与原程序的主表逐值相同"); 统筹 order of 12-25 and the
main board's note NOTE_TO_COORDINATOR_NDP_REJOIN_SCOPE_20261225.md (f9d22a9a...) section 1 ("造数里加两种窗 ... 三种取法的
输出与手算相符").  Synthetic truth only: the rehearsal root NDPNet-T1-REHEARSAL-r08 (real label-free inputs, the
S5 synthetic outcome); no label source is opened (t1_site.LabelGuard active).

usage: python -I -B t1_tietest.py compare <joint.json A> <joint.json B>
         every leaf of the main table (joint.json without 'extension') equal, exactly; then the same with one number
         changed by a factor 1 + 1e-12 must give exactly one difference.  Prints counts only.
       python -I -B t1_tietest.py ties <rehearsal root> <rejoin root> <cpu>
         reads the rehearsal root's three seeds as t1_rejoin3 does (same journal, receipts, pin, configuration), installs
         t1_iso, and runs two injected cases on one window of seed 20261006 (in memory; nothing on disk changes):
           A  the window's swap column i' is set to column i* (the column of seed 20261006's unique positive maximum)
              in all three seeds: one positive tie in 20261006 whose two cells predict identically in the other seeds;
           B  only cell (o*, i') of 20261006 is set equal to (o*, i*): one positive tie whose two cells differ in the
              other seeds.
         Per case: the original projected.joint stops with cl176_positive_tie; the isolated joint records that stop on
         the two pairs holding 20261006 with 1 window, the third pair complete; post-hoc rows of that window under the
         three rules match the hand computation (chosen cell, total_23 = D_dst at that cell, total_22 = the maximum);
         A: the three summaries agree, B: first vs last in ledger order differ; recon_ok is true exactly where the
         rule picks the K3a / CL168 cell or the case is A; tie kind 'row'; the duplicate-group match counts 1 (A,
         given the group) and 0 (B, given a group without the tied cell).  Prints OK/FAIL lines, no value."""
import hashlib
import json
import os
import sys
from pathlib import Path

RESULTS = []


def check(name, ok, detail=''):
    RESULTS.append((name, bool(ok)))
    print('%s %s %s' % ('OK  ' if ok else 'FAIL', name, detail), flush=True)


def leaves(x, path=''):
    if isinstance(x, dict):
        for k in sorted(x):
            yield from leaves(x[k], path + '/' + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, path + '/' + str(i))
    else:
        yield path, x


def main_table(j):
    return {k: v for k, v in j.items() if k != 'extension'}


def differ(u, v):
    a, b = list(leaves(u)), list(leaves(v))
    if [p for p, _ in a] != [p for p, _ in b]:
        return None
    return sum(1 for (_, x), (_, y) in zip(a, b) if not (x == y and type(x) is type(y)))


def compare_mode(pa, pb):
    A, B = json.loads(Path(pa).read_bytes()), json.loads(Path(pb).read_bytes())
    n = len(list(leaves(main_table(A))))
    check('main table leaves compared', n > 0, str(n))
    check('main table value by value: 0 differences', differ(main_table(A), main_table(B)) == 0)
    check('extension equal too', json.dumps(A.get('extension'), sort_keys=True) == json.dumps(B.get('extension'), sort_keys=True))
    first = next(p for p, x in leaves(main_table(B)) if type(x) is float and x != 0)
    node, parts = B, first.strip('/').split('/')
    for q in parts[:-1]:
        node = node[int(q)] if isinstance(node, list) else node[q]
    last = int(parts[-1]) if isinstance(node, list) else parts[-1]
    node[last] = node[last] * (1 + 1e-12)
    check('negative control: one number changed, exactly 1 difference', differ(main_table(A), main_table(B)) == 1)


def ties_mode(orig, rx, cpu):
    orig, rx = Path(orig), Path(rx)
    code, t1 = orig / 'code', orig / 't1'
    ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
    sys.path[:0] = [str(rx / 't1r'), str(t1), str(code / ENTRY), str(code)]
    import t1_run as w
    import t1_site as site
    import t1_iso as iso
    import t1_rejoin3 as rj
    w.platform()
    guard = site.LabelGuard(rx, sys.prefix)
    sys.addaudithook(guard.hook)
    guard.active = True
    osraw = (orig / 'launch/session.json').read_bytes()
    os_ = json.loads(osraw)
    check('rehearsal root', os_['mode'] == 'rehearsal' and w.REHEARSAL.fullmatch(os_['attempt']) is not None)
    w.inventory(code, os_['package_sha256'], os_['absent'])
    w.inventory(t1, os_['kit_sha256'], [])
    order, recs, head = rj.journal_state(orig / 'journal', os_['attempt'], hashlib.sha256(osraw).hexdigest())
    receipts = {x: recs['accepted-' + str(x)]['body']['private'] for x in rj.SEEDS}
    pin = recs['begin']['body']['pin']
    os.sched_setaffinity(0, {cpu})
    import numpy as np
    import torch
    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    import entry37 as t
    code_map, header = t.version()
    import main, bind_pc, env_link_pc
    cfg, inv = rj.configure(w, main, bind_pc, env_link_pc, np, torch, os_, t1, code, code_map, t)
    check('configuration identity = begin pin', main.identity(cfg) == pin)
    products, parts = [], {}
    for s in rj.SEEDS:
        p, parts[s] = main.accepted(orig / 'restricted', s, receipts[s], pin)
        products.append(p)
    import projected as P
    original = iso.install(P)
    ps = {p['seed']: p for p in products}
    ids = [r['id'] for r in products[0]['scenes']]
    M = P.draws.build_matrix(len(ids))
    a, b, c = rj.SEEDS
    name = cfg['model']

    def table(s, k):
        sc = ps[s]['scenes'][k]
        n, L = len(sc['slots']) - 1, len(sc['outside'])
        return P.k31_tables(ps[s]['scenes'], k, dict(n_occ=n, L_w=L))[0]['top1']

    def idbytes(k, i):
        return str(ps[a]['scenes'][k]['outside'][i]).encode('utf-8')

    # window choice: L >= 3, n = 31, seed a has a unique positive maximum at (o*, i*); seeds b and c have no maximum in
    # columns i* or i'; D_b and D_c differ between (o*, i*) and (o*, i'); prefer i' whose ledger order and ID-byte order
    # disagree with i*'s, so that the CL168 rule and the first-in-ledger rule pick different cells in case B.
    pick = None
    for prefer in (True, False):
        for k in range(len(ids)):
            sc = ps[a]['scenes'][k]
            n, L = len(sc['slots']) - 1, len(sc['outside'])
            if L < 3 or n != P.WIDTH:
                continue
            Da, Db, Dc = table(a, k), table(b, k), table(c, k)
            m = Da.max()
            if not m > 0 or int((Da == m).sum()) != 1:
                continue
            o, i = map(int, np.unravel_index(int(np.argmax(Da)), Da.shape))
            cols_b = {int(x) % L for x in np.flatnonzero(Db.ravel() == Db.max())}
            cols_c = {int(x) % L for x in np.flatnonzero(Dc.ravel() == Dc.max())}
            for j in range(L):
                if j == i or {i, j} & (cols_b | cols_c):
                    continue
                if abs(Db[o, i] - Db[o, j]) <= 1e-3 or abs(Dc[o, i] - Dc[o, j]) <= 1e-3:
                    continue
                if prefer and not ((j < i) == (idbytes(k, j) > idbytes(k, i))):
                    continue
                pick = (k, o, i, j, n, L)
                break
            if pick:
                break
        if pick:
            break
    check('a window for the injection found', pick is not None, '' if pick is None else 'k=%d L=%d' % (pick[0], pick[5]))
    if pick is None:
        return
    k, o, i, j, n, L = pick
    sid = ids[k]
    saved = {s: (list(ps[s]['scenes'][k]['action_ade']), ps[s]['scenes'][k]['winner']) for s in rj.SEEDS}

    def reidx(oo, jj):
        return 1 + n + oo * L + jj

    def rewinner(s):
        win, _ = P.step1a.original_winner(P.Windows(ps[s]['scenes'])[sid])
        ps[s]['scenes'][k]['winner'] = None if win is None else [win[1], win[4]]

    def restore():
        for s in rj.SEEDS:
            ps[s]['scenes'][k]['action_ade'] = list(saved[s][0])
            ps[s]['scenes'][k]['winner'] = saved[s][1]

    def run_case(tag, dup, explained_expected):
        iso.STATE['pairs'].clear()
        iso.STATE['capture'].clear()
        try:
            original(name, products, matrix=M)
            check(tag + ' original projected.joint stops', False, 'no exception')
        except Exception as e:
            check(tag + ' original projected.joint stops with cl176_positive_tie', iso.word(e) == 'cl176_positive_tie',
                  type(e).__name__)
        iso.STATE['pairs'].clear()
        iso.STATE['capture'].clear()
        jx = P.joint(name, products, matrix=M)
        pairs = jx['pairs']
        ka, kb, kc = '%d-%d' % (a, b), '%d-%d' % (a, c), '%d-%d' % (b, c)
        for key in (ka, kb):
            r = pairs[key]['cl176']
            check(tag + ' %s cl176 not_output, 1 window' % key,
                  r.get('status') == 'not_output' and r.get('code') == 'cl176_positive_tie' and r.get('windows') == 1
                  and r.get('seeds_with_tie_windows') == {str(a): 1, key.split('-')[1]: 0}, json.dumps(r))
            it = pairs[key]['item11']
            check(tag + ' %s cl168 and item11 present' % key, 'tables' in pairs[key]['cl168'] and it is not None
                  and not (isinstance(it, dict) and it.get('status') in ('not_output', 'not_run')))
        check(tag + ' %s complete' % kc, 'tables' in pairs[kc]['cl176'] and 'tables' in pairs[kc]['cl168'])
        check(tag + ' ordinary present for every seed', set(jx['ordinary']) == {str(x) for x in rj.SEEDS})
        check(tag + ' projection status', isinstance(jx['projection'], dict) and jx['projection'].get('status') == 'complete',
              str(jx['projection'].get('status')))
        printable, restricted = iso.posthoc(P, dup, keep={sid})
        Da = table(a, k)
        hit = [int(x) for x in np.flatnonzero(Da.ravel() == Da.max())]
        check(tag + ' seed a has exactly the two tied cells', hit == sorted([o * L + i, o * L + j]), str(hit))
        hand = dict(ledger_first=min(hit), ledger_last=max(hit),
                    cl168_order=min(hit, key=lambda p: (p // L, idbytes(k, p % L))))
        reg = hand['cl168_order']
        for key, dst in ((ka, b), (kb, c)):
            pp = printable['pairs'].get(key)
            check(tag + ' %s post-hoc present' % key, pp is not None)
            if pp is None:
                continue
            Dd = table(dst, k).ravel()
            for rule, cell in hand.items():
                rows = restricted['pairs'][key]['rows'][rule]
                ok = len(rows) == 1 and rows[0]['a_a'] == cell and rows[0]['total_23'] == float(Dd[cell]) \
                    and rows[0]['total_22'] == float(Da.max())
                check(tag + ' %s %s: chosen cell and totals equal the hand computation' % (key, rule), ok)
                want = (cell == reg) or tag == 'A'
                check(tag + ' %s %s: recon_ok %s as expected' % (key, rule, want), pp['by_rule'][rule]['recon_ok'] is want)
            check(tag + ' %s tie counts' % key, pp['tie_windows'] == 1 and pp['tie_incidences'] == 1
                  and pp['kinds'] == dict(row=1, column=0, mixed=0), json.dumps(pp['kinds']))
            check(tag + ' %s duplicate-group match %s' % (key, explained_expected),
                  pp['explained_by_duplicate_predictions'] == explained_expected)
            cmpd = pp['compare']
            if tag == 'A':
                check(tag + ' %s three rules agree (independent of choice)' % key, pp['independent_of_choice'] is True,
                      json.dumps({x: v['differ'] for x, v in cmpd.items()}))
            else:
                first_last = cmpd['ledger_first vs ledger_last']['differ']
                c168_first = cmpd['cl168_order vs ledger_first']['differ']
                check(tag + ' %s first vs last in ledger order differ' % key,
                      pp['independent_of_choice'] is False and first_last and first_last > 0, str(first_last))
                check(tag + ' %s CL168 vs first: %s' % (key, 'equal' if reg == hand['ledger_first'] else 'differ'),
                      (c168_first == 0) if reg == hand['ledger_first'] else (c168_first > 0), str(c168_first))
        return printable

    # case A: column copy in all three seeds
    for s in rj.SEEDS:
        ade = ps[s]['scenes'][k]['action_ade']
        for oo in range(n):
            ade[reidx(oo, j)] = ade[reidx(oo, i)]
        rewinner(s)
    run_case('A', {str(a): {sid: [sorted([o * L + i, o * L + j])]}}, 1)
    restore()
    # case B: one cell in seed a only
    ade = ps[a]['scenes'][k]['action_ade']
    ade[reidx(o, j)] = ade[reidx(o, i)]
    rewinner(a)
    other = [x for x in range(L) if x not in (i, j)][0]
    run_case('B', {str(a): {sid: [sorted([o * L + i, o * L + other])]}}, 0)
    restore()
    check('label guard refused nothing', not guard.refused, str(len(guard.refused)))


if __name__ == '__main__':
    args = sys.argv[1:]
    try:
        if args[:1] == ['compare'] and len(args) == 3:
            compare_mode(args[1], args[2])
        elif args[:1] == ['ties'] and len(args) == 4:
            ties_mode(args[1], args[2], int(args[3]))
        else:
            print('usage: t1_tietest.py compare <a> <b> | ties <rehearsal root> <rejoin root> <cpu>')
            sys.exit(2)
    except Exception as exc:
        import traceback
        check('no exception', False, type(exc).__name__ + ' ' + ' | '.join(traceback.format_exc().splitlines()[-3:])[:600])
    bad = [n for n, ok in RESULTS if not ok]
    print('checks %d failed %d' % (len(RESULTS), len(bad)))
    print('RESULT:', 'PASS' if not bad else 'FAIL')
    sys.exit(1 if bad else 0)
