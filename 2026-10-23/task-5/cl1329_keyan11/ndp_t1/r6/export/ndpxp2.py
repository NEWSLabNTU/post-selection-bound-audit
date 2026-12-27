"""NDPNet T1 rejoin: export of the post-hoc CL176 tie-rule comparison (research 11, 2026-12-25).

Order: owner ruling 2026-12-25 10:24 ("CL176 的三种取法对照和无标签重复候选检查，照建议件第二节给"); recommendation
9b416fa3... section 2: for a pair whose CL176 stopped on positive ties, a post-hoc, unregistered table over three tie
rules (K3a / CL168 order; first in ledger order; last in ledger order); where the three agree within 1e-9, one value
and "independent of the choice"; otherwise the range and no reading.
Input: the rejoin root's restricted/posthoc_cl176.json, written by t1_iso.posthoc() (869341b2..., lines 293-372) after
the registered joint, and journal/primary (both digests pinned by the caller).  Reading path, host checks and file
checks are ndpx4's (reader(), ndpx3's directory/regular rules), imported unchanged from beside this file.
What leaves, per tied pair: for every CL176 table row ('T<table> | <item> | <direction> | <stat>') and every field of
the row, either {value, independent_of_choice: true} or {range: [min, max], independent_of_choice: false,
reading: null}; per rule the reconciliation flag and the positive-tie count; the leaf-by-leaf comparison counts; the
tie counts (windows, incidences, row/column/mixed, how many lie inside a label-free duplicate group).
What never leaves: the 'ties' detail (seed, window, positions) and any per-window row.
usage: python -I -B ndpxp2.py <attempt> <rejoin root> <posthoc sha256> <primary sha256> <binding> [shape]
  shape: print only the size, digest and shape (as in a rehearsal), also for the formal attempt (a walk before the
  value line).
Version 2 (2026-12-25): ndpxp1 (7264c523...) required every field of a 'compare' entry to be int, bool or None; the
writer t1_iso.compare() (869341b2..., line 290) stores 'rows' as the sorted list of differing row labels
('T<table> <item> | <direction> | <stat>', no values), so the formal shape walk held at '<pair>.compare' (ssh #11540,
nothing printed).  ndpxp2 checks 'rows' as a list of strings and passes the labels through; leaves, differ and
same_structure keep the int/bool/None check.  Nothing else changed."""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ndpx3 as X
import ndpx4 as X4

need, Hold, canon, sha = X.need, X.Hold, X.canon, X.sha
RULES = ('cl168_order', 'ledger_first', 'ledger_last')
TOL = 1e-9
CAP = 4 * 1024 * 1024
REQUIRED = ('journal/primary', 'restricted/posthoc_cl176.json')


def merge(vals, k, depth=0):
    """vals: the three rules' values of one field.  Numbers: within TOL -> one value; else range.  Objects (lists
    already turned into index-keyed objects by ndpx4.table) are merged key by key."""
    need(depth < 8, k)
    if all(type(v) is dict for v in vals) and all(sorted(v) == sorted(vals[0]) for v in vals):
        return {a: merge([v[a] for v in vals], k, depth + 1) for a in sorted(vals[0])}
    nums = [v for v in vals if type(v) in (int, float) and type(v) is not bool]
    if len(nums) == len(vals):
        for v in nums:
            need(math.isfinite(v), k)
        lo, hi = min(nums), max(nums)
        if hi - lo <= TOL:
            return dict(value=vals[0], independent_of_choice=True)
        return dict(range=[lo, hi], independent_of_choice=False, reading=None)
    need(all(v is None or type(v) in (bool, str, int, float, dict) for v in vals), k)
    if all(v == vals[0] for v in vals):
        return dict(value=vals[0], independent_of_choice=True)
    return dict(by_rule={r: v for r, v in zip(RULES, vals)}, independent_of_choice=False, reading=None)


def pair_table(p, key):
    need(type(p) is dict and set(p) >= {'summaries', 'compare', 'ties', 'by_rule'}, key)
    S = p['summaries']
    need(type(S) is dict and tuple(sorted(S)) == tuple(sorted(RULES)), key + '.rules')
    T = {r: X4.table(S[r], key + '.' + r) for r in RULES}
    labels = list(T[RULES[0]]['rows'])
    same_rows = all(list(T[r]['rows']) == labels for r in RULES)
    rows = {}
    for lab in labels:
        if not all(lab in T[r]['rows'] for r in RULES):
            rows[lab] = dict(missing_in_some_rule=True)
            continue
        fields = sorted(set().union(*(T[r]['rows'][lab] for r in RULES)))
        rows[lab] = {f: merge([T[r]['rows'][lab].get(f) for r in RULES], key + '.' + lab) for f in fields}
    by_rule = {}
    for r in RULES:
        b = p['by_rule'].get(r)
        need(type(b) is dict and type(b.get('recon_ok')) is bool and type(b.get('positive_ties')) is int, key + '.by_rule')
        by_rule[r] = dict(recon_ok=b['recon_ok'], positive_ties=b['positive_ties'])
    cmp = {}
    for name, v in p['compare'].items():
        need(type(v) is dict, key + '.compare')
        cmp[name] = {f: v.get(f) for f in ('leaves', 'differ', 'same_structure')}
        need(all(x is None or type(x) in (int, bool) for x in cmp[name].values()), key + '.compare')
        need(type(v.get('rows')) is list and all(type(x) is str for x in v['rows']), key + '.compare.rows')
        cmp[name]['rows'] = list(v['rows'])
    ties = p['ties']
    need(type(ties) is list, key + '.ties')
    kinds = dict(row=0, column=0, mixed=0)
    windows, in_dup, dup_known = set(), 0, True
    for t in ties:
        need(type(t) is dict and type(t.get('positions')) is list and type(t.get('L')) is int and t['L'] > 0, key)
        windows.add((t.get('seed'), t.get('window')))
        hit = t['positions']
        slots, cands = {h // t['L'] for h in hit}, {h % t['L'] for h in hit}
        kinds['column' if len(cands) == 1 else 'row' if len(slots) == 1 else 'mixed'] += 1
        if t.get('duplicate_group') is None:
            dup_known = False
        else:
            in_dup += bool(t['duplicate_group'])
    agree = all(v['same_structure'] and v['differ'] == 0 for v in cmp.values())
    return dict(rows=rows, same_row_labels=same_rows, by_rule=by_rule,
                compare=cmp, independent_of_choice_all=agree,
                ties=dict(windows=len(windows), incidences=len(ties), kinds=kinds,
                          inside_duplicate_group=in_dup if dup_known else None))


def consume(attempt, root, want_post, want_primary):
    import pwd
    import socket
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and
         socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == X.UID and
         pwd.getpwuid(X.UID).pw_name == 'thsxw', 'host')
    orig_root = '/home/thsxw/cl1330_ndp_t1_' + attempt
    need(re.fullmatch(re.escape(orig_root) + '_rejoin_r[0-9]{2}', root) is not None, 'rejoin root')
    from contextlib import ExitStack
    with ExitStack() as stack:
        seen, ids = [], set()
        read = X4.reader(stack, root, REQUIRED, (), seen, ids)
        prim = read('journal/primary')
        need(sha(prim) == want_primary, 'primary')
        need(json.loads(prim).get('attempt') == attempt + '-rejoin', 'primary attempt')
        raw = read('restricted/posthoc_cl176.json')
        need(sha(raw) == want_post, 'posthoc digest')
        need(seen[0] == set(REQUIRED), 'path')
    d = json.loads(raw)
    need(type(d) is dict and type(d.get('pairs')) is dict and d['pairs'], 'posthoc pairs')
    out = {}
    for key, p in sorted(d['pairs'].items()):
        need(re.fullmatch('[0-9]{8}-[0-9]{8}', key) is not None, 'pair key')
        out[key] = pair_table(p, key)
    return out


def run(attempt, root, want_post, want_primary, binding, shape_only=False):
    field = 'schema'
    try:
        need(attempt == X.FORMAL or X.REHEARSAL.fullmatch(attempt), 'attempt')
        need(X4.LABEL.fullmatch(binding) is not None, 'binding')
        data = consume(attempt, root, want_post, want_primary)
        out = canon(dict(extraction=attempt + '-ndpxp1-r1', attempt=attempt, rejoin_root=root, binding=binding,
                         rules=list(RULES), tolerance=TOL, posthoc=data, registered=False))
        need(len(out) <= CAP, 'size')
    except Hold as e:
        field = e.args[0]
    except Exception as e:
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        field = 'exception %s at %s' % (type(e).__name__, ' < '.join(
            '%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name) for f in reversed(frames[-4:])))
    else:
        if attempt == X.FORMAL and not shape_only:
            sys.stdout.buffer.write(b'NDPXP ' + out + b'\n')
        else:
            sys.stdout.buffer.write(('NDPXP_STATUS %d %s\n' % (len(out), sha(out))).encode('ascii'))
            shape = {k: dict(rows=len(v['rows']), agree=v['independent_of_choice_all'],
                             fields_differ=sum(1 for r in v['rows'].values() for f in r.values()
                                               if type(f) is dict and f.get('independent_of_choice') is False))
                     for k, v in data.items()}
            sys.stdout.buffer.write(('NDPXP_SHAPE %s\n' % json.dumps(shape, sort_keys=True)).encode('ascii'))
        return 0
    sys.stdout.buffer.write(b'HOLD ' + field.encode('ascii', 'backslashreplace') + b'\n')
    return 1


if __name__ == '__main__':
    a = sys.argv[1:]
    need(len(a) == 5 or (len(a) == 6 and a[5] == "shape"), "usage")
    sys.exit(run(*a[:5], shape_only=len(a) == 6))
