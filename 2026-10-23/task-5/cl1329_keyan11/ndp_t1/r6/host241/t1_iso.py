"""NDPNet T1 rejoin: the extension of main.joint with its blocks isolated (research 11, 2026-12-25).

Order: owner ruling 2026-12-25 10:24 (ORDER_OWNER_T1_REJOIN_20261225.md): "CL176 那一停接住，只记在它那一对上，主表、
K3a、K3b、第 11 项、S5 照常出"; recommendation RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md (9b416fa3...) section 2
items 2-5.

What changes, and only this.  install(projected) replaces the module attribute projected.joint (main.joint calls it at
main.py line 309, after every main-table quantity has been computed) by joint() below.  joint() is projected.joint
(projected.py lines 270-306) line for line, with pair() (projected.py lines 221-239) replaced by pair_iso(), which
calls the same functions in the same order, each block in its own try:
  K3a  WR.cl168_run + summary            (per pair; the t3 targets of CL176 come from it)
  CL176 WR.cl176_run + summary           (per pair; needs K3a of that pair)
  item 11 item11.item11(r["rows"])       (per pair; needs K3a of that pair)
  K3b  the two ratio-of-means directions (per pair; need K3a of that pair; ordinary() as in the original)
  S5   site()                            (already catches its own failures, unchanged)
A block that raises records only its own stop: {"status": "not_output", "error": <type>, "code": <first argument
when it is a short word>}; a positive-tie stop of CL176 also records the number of windows with a positive tie in
either seed of the pair ("未出：正向并列，N 窗", recommendation item 3), counted with the registered oracle176 on the
same gain tables; no value.  A block whose input block stopped records {"status": "not_run", "after": <block>}.
When no block stops the output is identical, key for key and in the same order, to projected.joint's.
projected.py itself, wrappers.py and main.py are not modified (their bytes are the package's).

posthoc(): the post-hoc, non-registered CL176 sensitivity of recommendation item 4, computed after the registered
joint has been written.  For every pair whose CL176 stopped on positive ties it runs cl176 three times, choosing a tied
cell by (a) the K3a / CL168 registered order (smallest outgoing slot, then incoming ID in UTF-8 bytes), (b) the first
in ledger order (what oracle176 takes), (c) the last in ledger order.  The three runs use a private copy of
wrappers.py with exactly two lines removed: the positive-tie stop and the reconciliation stop of cl176_run (the
reconciliation result is kept in 'recon'); oracle176 is replaced by the chosen rule.  The three summaries are compared
leaf by leaf (tolerance 1e-9).  Only counts and booleans are returned for printing; the summaries themselves go to a
restricted file in the new root.  Tie incidences are matched with the label-free duplicate groups when given.
Version r2 (2026-12-25): r1 (0150944577...) read the stop word from args[0]; womdr.common.Stop puts 'category: detail'
there, so the positive-tie stop was not recognised and its window count not taken (test_rejoin_04 run01, F1).  word()
now reads Stop.category first.  No other change.
Version r3 (2026-12-25): posthoc() takes keep, a set of window ids whose per-window cl176 rows of each rule are kept
in the restricted result (for the synthetic tie test's hand computation on 241).  Default empty: nothing changes."""
import importlib.util
import json
import re
import sys
import types
from types import SimpleNamespace

import numpy as np

WORD = re.compile(r'[A-Za-z0-9_][A-Za-z0-9_ .:-]{0,79}')
STATE = dict(pairs={}, capture={}, installed=False)
TOL = 1e-9
RULES = ('cl168_order', 'ledger_first', 'ledger_last')
CUT_TIE = ("    if chk['positive_ties']:\n"
           "        raise Stop('cl176_positive_tie', 'positive tied swap maximum (CL176 requires zero, even at L=1)')\n")
CUT_RECON = ("    if not ok:\n"
             "        raise Stop('cl176_reconciliation', 'rc 3')\n")


def word(exc):
    # womdr.common.Stop keeps its bounded label in .category (its args[0] is 'category: detail')
    a = getattr(exc, 'category', None)
    if not isinstance(a, str):
        a = exc.args[0] if exc.args and isinstance(exc.args[0], str) else ''
    return a if WORD.fullmatch(a) else ''


def stopped(exc, **extra):
    return dict(status='not_output', error=type(exc).__name__, code=word(exc), **extra)


def tie_windows(P, a, b, products, led, ids):
    """Windows of pair (a, b) where oracle176 finds more than one positive maximum in either seed: (windows, per seed)."""
    per, union = {str(a): 0, str(b): 0}, 0
    for k, sid in enumerate(ids):
        hit = False
        for s in (a, b):
            w = led[s]['windows'][sid]
            if not int(w['L_w']):
                continue
            flat = P.k31_tables(products[s]['scenes'], k, w)[0]['top1'].ravel()
            _, t = P.WR.oracle176(flat)
            if t > 1:
                per[str(s)] += 1
                hit = True
        union += hit
    return union, per


def pair_iso(P, a, b, led, products, ids, M, m_mm):
    C, WR, draws, step1a, item11 = P.C, P.WR, P.draws, P.step1a, P.item11
    key = '%d-%d' % (a, b)
    blocks = {}
    out, q = {}, {}
    r = r176 = None
    try:
        r = WR.cl168_run(led[a], led[b], m_mm, ids, M[:C.PREFIX_ROWS])
        v = r["values"]
        t3 = {"23": v["T3|st|mean"], "32": v["T3|ts|mean"],
              "22": led[a]["t1"]["H (oracle headroom)"], "33": led[b]["t1"]["H (oracle headroom)"]}
    except Exception as exc:
        r = None
        blocks['cl168'] = stopped(exc)
    if r is not None:
        try:
            r176 = WR.cl176_run(P.A172, a, b, (ids, products[a]["scenes"]), (ids, products[b]["scenes"]),
                                led[a]["windows"], led[b]["windows"], ids, t3, v["T4|same"],
                                M[:C.PREFIX_ROWS], both_target=v["T4|both_abstain"])
        except Exception as exc:
            r176 = None
            extra = {}
            if word(exc) == 'cl176_positive_tie':
                try:
                    n, per = tie_windows(P, a, b, products, led, ids)
                    extra = dict(reason='positive_tie', windows=n, seeds_with_tie_windows=per)
                except Exception as exc2:
                    extra = dict(reason='positive_tie', windows=None, count_error=type(exc2).__name__)
            blocks['cl176'] = stopped(exc, **extra)
        STATE['capture'][key] = dict(a=a, b=b, t3=t3, same=v["T4|same"], both=v["T4|both_abstain"])
    # the original dict(cl168=summary(r), cl176=summary(r176), item11=item11.item11(r["rows"])), block by block
    if r is not None:
        try:
            out['cl168'] = P.summary(r)
        except Exception as exc:
            blocks['cl168'] = stopped(exc)
    out.setdefault('cl168', blocks.get('cl168'))
    if r is None:
        out['cl176'] = blocks['cl176'] = dict(status='not_run', after='cl168')
    elif r176 is not None:
        try:
            out['cl176'] = P.summary(r176)
        except Exception as exc:
            out['cl176'] = blocks['cl176'] = stopped(exc)
    else:
        out['cl176'] = blocks['cl176']
    if r is None:
        out['item11'] = blocks['item11'] = dict(status='not_run', after='cl168')
    else:
        try:
            out['item11'] = item11.item11(r["rows"])
        except Exception as exc:
            out['item11'] = blocks['item11'] = stopped(exc)
    ratio_stops = {}
    for src, dst, d, t in ((a, b, "st", "t"), (b, a, "ts", "s")):
        name = '%d->%d' % (src, dst)
        if r is None:
            ratio_stops[name] = dict(status='not_run', after='cl168')
            continue
        try:
            num = np.array([row["g_" + d] for row in r["rows"]])
            den = np.array([row["H_" + t] for row in r["rows"]])
            rd, (sn, cn, sd, cd) = draws.ratio_of_means_draws(draws.Draws(M), num, den, len(M))
            prefix = step1a.compare_prefix(r["series"][d], rd, sn, cn)
            point = WR.ratio(WR.smean(num), WR.smean(den))
            q[(src, dst)] = (dict(point=point, A98=draws.strict_band(rd, "A98")[0], prefix_check=prefix), rd)
        except Exception as exc:
            ratio_stops[name] = stopped(exc)
    if ratio_stops:
        out['ratio_stops'] = ratio_stops
        blocks['ratios'] = ratio_stops
    STATE['pairs'][key] = {k: (v if isinstance(v, dict) and v.get('status') in ('not_output', 'not_run') else 'complete')
                           for k, v in dict(cl168=blocks.get('cl168'), cl176=blocks.get('cl176'),
                                            item11=blocks.get('item11'), ratios=blocks.get('ratios')).items()}
    return out, q


def make_joint(P):
    C, draws, writers = P.C, P.draws, P.writers
    need, ledger, site = P.need, P.ledger, P.site

    def joint(name, products, matrix=None):
        """projected.joint, lines 270-306, with pair_iso in place of pair."""
        need(name in P.SITE and tuple(p["seed"] for p in products) == tuple(C.SEEDS), "three seeds in order")
        ids = [row["id"] for row in products[0]["scenes"]]
        need(len(ids) > C.SUPPRESS_AT and len(set(ids)) == len(ids), "distinct support")
        M = draws.build_matrix(len(ids)) if matrix is None else matrix
        need(M.shape == (C.TOTAL_ROWS, len(ids)), "shared matrix shape")
        sha = draws.matrix_digest(M)
        for p in products:
            need(p["model"] == name and [row["id"] for row in p["scenes"]] == ids
                 and p["ordered_ids_sha256"] == C.ids_digest(ids) and p["bootstrap"]["sha"] == sha, "joint roster")
            for a, b in zip(products[0]["scenes"], p["scenes"]):
                need((a["slots"], a["outside"], a["fold"]) == (b["slots"], b["outside"], b["fold"]),
                     "physical identity")
        ps = {p["seed"]: p for p in products}
        passing = [s for s in C.SEEDS if ps[s]["gate"]["pass"] is True]
        label = "two of three registered seeds pass" if len(passing) == 2 else None
        ref = C.REFERENCE_SEED if C.REFERENCE_SEED in passing or not passing else min(passing)
        m_mm = .01 * ps[ref]["summary"]["E"]["mean"]
        led = {s: ledger(ps[s]) for s in passing} if len(passing) >= 2 else {}
        STATE['capture']['_'] = dict(led=led, ps=ps, ids=ids, M=M, m_mm=m_mm)
        pairs, missing, q = {}, [], {}
        for a, b in C.PAIRS:
            key = "%d-%d" % (a, b)
            if a not in led or b not in led:
                missing.append(key)
                continue
            result, ratios = pair_iso(P, a, b, led, ps, ids, M, m_mm)
            result.update(source=a, target=b, label=label)
            pairs[key] = result
            q.update(ratios)
        ordinary = {}
        for b in C.SEEDS:
            incoming = [(a, q[(a, b)]) for a in C.SEEDS if (a, b) in q]
            terms = {"Q_%d" % a: stats for a, (stats, _) in incoming}
            if len(incoming) == 2:
                (_, (u, x)), (_, (v, y)) = incoming
                t = None if u["point"] is None or v["point"] is None else (u["point"] + v["point"]) / 2
                terms["T"] = dict(point=t, A98=draws.strict_band((x + y) / 2, "A98")[0])
            else:
                terms["T"] = dict(point=None, A98=None, reason="two passing incoming sources required")
            terms.update(archive_only=b not in passing, label=label)
            ordinary[str(b)] = terms
        projection = site(name, products, ids, passing)
        STATE['projection'] = projection.get('status') if isinstance(projection, dict) else None
        return writers._clean(dict(pairs=pairs, missing_pairs=missing, ordinary=ordinary, reference_seed=ref,
                                   m_mm=m_mm, passing=passing, label=label, projection=projection))
    return joint


def install(projected):
    """Replace projected.joint by the isolated joint; return the original function."""
    if STATE['installed']:
        raise RuntimeError('installed twice')
    original = projected.joint
    projected.joint = make_joint(projected)
    STATE['installed'] = True
    STATE['original'] = original
    return original


# ------------------------------------------------------------------------------------------- post-hoc (not registered)
def variant_module(P):
    """A private copy of wrappers.py with the two cl176 stops removed (each text must occur exactly once)."""
    path = P.DEV / 'womdr/wrappers.py'
    src = path.read_text(encoding='utf-8')
    for cut in (CUT_TIE, CUT_RECON):
        if src.count(cut) != 1:
            raise RuntimeError('variant text')
        src = src.replace(cut, '')
    spec = importlib.util.spec_from_file_location('womdr._k31_posthoc176', path)
    mod = importlib.util.module_from_spec(spec)
    exec(compile(src, str(path), 'exec'), mod.__dict__)
    mod.K = P.WIDTH
    return mod


def make_rule(rule, ctx, ties):
    def oracle(flat):
        if flat.size == 0 or float(flat.max()) <= 0:
            return None, 0
        hit = np.flatnonzero(flat == flat.max())
        if len(hit) > 1:
            ties.append((ctx['k'], ctx['s'], [int(x) for x in hit], len(ctx['outside'])))
        if rule == 'ledger_first':
            j = int(hit[0])
        elif rule == 'ledger_last':
            j = int(hit[-1])
        else:
            L = len(ctx['outside'])
            j = int(min(hit, key=lambda p: (int(p) // L, str(ctx['outside'][int(p) % L]).encode('utf-8'))))
        return j, int(len(hit))
    return oracle


def leaves(x, path=''):
    if isinstance(x, dict):
        for k in sorted(x):
            yield from leaves(x[k], path + '/' + str(k))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            yield from leaves(v, path + '/' + str(i))
    else:
        yield path, x


def compare(u, v):
    """Leaf-by-leaf comparison of two summaries: (leaves, differing leaves, structure equal, labels of differing rows)."""
    a, b = list(leaves(u)), list(leaves(v))
    if [p for p, _ in a] != [p for p, _ in b]:
        return dict(leaves=len(a), differ=None, same_structure=False, rows=[])
    n, rows = 0, set()
    for (p, x), (_, y) in zip(a, b):
        num = isinstance(x, (int, float)) and not isinstance(x, bool) and isinstance(y, (int, float)) \
            and not isinstance(y, bool)
        same = (abs(float(x) - float(y)) <= TOL) if num else (x == y)
        if not same:
            n += 1
            parts = p.split('/')
            if len(parts) > 2 and parts[1] == 'tables':
                row = u['tables'][int(parts[2])]
                rows.add('T%s %s | %s | %s' % (row.get('table'), row.get('item'), row.get('direction'), row.get('stat')))
            else:
                rows.add('/'.join(parts[:3]))
    return dict(leaves=len(a), differ=n, same_structure=True, rows=sorted(rows))


def posthoc(P, dup=None, keep=()):
    """Returns (printable, restricted).  printable holds counts and booleans only."""
    keep = set(keep)
    kept = {}
    cap = STATE['capture'].get('_')
    todo = [k for k, s in STATE['pairs'].items() if isinstance(s.get('cl176'), dict)
            and s['cl176'].get('status') == 'not_output' and s['cl176'].get('code') == 'cl176_positive_tie']
    printable, restricted = dict(pairs={}, rules=list(RULES), tolerance=TOL), dict(pairs={})
    if not todo:
        return printable, restricted
    W = variant_module(P)
    ctx = dict(k=None, s=None, outside=None)
    led, ps, ids, M = cap['led'], cap['ps'], cap['ids'], cap['M']
    C = P.C

    def window_tables(store, k, window):
        ctx['k'] = k
        ctx['outside'] = store[k]['outside']
        return P.k31_tables(store, k, window)
    for key in todo:
        c = STATE['capture'][key]
        a, b = c['a'], c['b']
        res, sums, ties_by_rule = {}, {}, {}
        for rule in RULES:
            ties = []
            seq = iter(('a', 'b') * len(ids))

            def tagged(flat, _o=make_rule(rule, ctx, ties)):
                ctx['s'] = next(seq)
                return _o(flat)
            W.oracle176 = tagged
            A = SimpleNamespace(full_fit=P.A172.full_fit, b7_window=P.A172.b7_window, spearman=P.A172.spearman,
                                window_tables=window_tables)
            r = W.cl176_run(A, a, b, (ids, ps[a]["scenes"]), (ids, ps[b]["scenes"]), led[a]["windows"],
                            led[b]["windows"], ids, c['t3'], c['same'], M[:C.PREFIX_ROWS], both_target=c['both'])
            res[rule] = P.writers._clean(P.summary(r))
            sums[rule] = dict(recon_ok=bool(r['recon']['ok']), positive_ties=int(r['checks']['positive_ties']))
            ties_by_rule[rule] = ties
            if keep:
                kept.setdefault(key, {})[rule] = [P.writers._clean(row) for row in r['rows']
                                                  if row['scenario_id'] in keep]
        cmp = {'%s vs %s' % (x, y): compare(res[x], res[y])
               for x, y in (('cl168_order', 'ledger_first'), ('ledger_first', 'ledger_last'),
                            ('cl168_order', 'ledger_last'))}
        same_all = all(v['same_structure'] and v['differ'] == 0 for v in cmp.values())
        inc = ties_by_rule['ledger_first']
        kinds = dict(row=0, column=0, mixed=0)
        explained = None if dup is None else 0
        tie_windows = set()
        detail = []
        for k, s, hit, L in inc:
            seed = a if s == 'a' else b
            tie_windows.add(k)
            slots, cands = {h // L for h in hit}, {h % L for h in hit}
            kinds['column' if len(cands) == 1 else 'row' if len(slots) == 1 else 'mixed'] += 1
            ok = None
            if dup is not None:
                groups = dup.get(str(seed), {}).get(ids[k], [])
                ok = any(set(hit) <= set(g) for g in groups)
                explained += bool(ok)
            detail.append(dict(seed=seed, window=ids[k], positions=hit, L=L, duplicate_group=ok))
        printable['pairs'][key] = dict(tie_windows=len(tie_windows), tie_incidences=len(inc), kinds=kinds,
                                       explained_by_duplicate_predictions=explained, by_rule=sums,
                                       compare={k: dict(leaves=v['leaves'], differ=v['differ'],
                                                        same_structure=v['same_structure'], rows=v['rows'])
                                                for k, v in cmp.items()},
                                       independent_of_choice=same_all)
        restricted['pairs'][key] = dict(summaries=res, compare=cmp, ties=detail, by_rule=sums)
        if key in kept:
            restricted['pairs'][key]['rows'] = kept[key]
    return printable, restricted
