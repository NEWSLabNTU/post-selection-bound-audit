"""Batch 2, order of the coordinator saved as ORDER_TONGCHOU_B2_BATCH2_20261226.md item 2 (research 11, 2026-12-26):
why 115 replaceable windows share no key between NDPNet and Wayformer.

Reads object identifiers of seed 20261006, the first passing seed whose menus b2_sec2_01 used (it checked that the
menus are equal across the three seeds):
  NDPNet  restricted/20261006/actions.jsonl of the T1 record: each line is parsed whole; fields id, slots, outside are
          kept, every other field is dropped at once;
  Wayformer REDUCED.bin of seed 06: decoded whole by deep_02.reduced_load; the menu rows' slots and outs and the
          window id of b7 are kept, the rest is dropped at once.
No error, gain or other value is kept, computed or printed.  An audit hook refuses every other open (the two record
files, the two bound modules, the output folder, the interpreter, /proc /dev /sys); DenseTNT and AutoBot files are not
opened.

Keys as b2_sec2_01 builds them through deep_sec4_01.keys_of: ('R', outgoing roster object, incoming outside object),
roster = slots[1:] (Wayformer: the non-empty slots), the menu = every roster object with every outside object.  So a
window has no common key exactly when the two rosters share no object or the two outside lists share no object.
Printed for each of the 115 windows: slot 0 on each side and whether equal; roster and outside sizes; roster overlap,
outside overlap and the two cross overlaps; overlap of all objects; identifier types and integer ranges; empty
Wayformer slots; whether the window id contains slot 0.  Counts over the 115.  Up to three windows in full.
Property: the windows with no common key number 115 (batch 1 output, look_sec2_02_call01.txt line 82) among 3,247
windows in both menus (line 28), and on every window "no common key" equals "roster overlap or outside overlap is
empty".  Must fail (selftest): a window whose lists share one roster object and one outside object has a common key.
usage: python -I -B b2_k115_01.py selftest|run <W> [<out>]"""
import hashlib
import importlib.util
import json
import os
import re
import sys
import time

SEED = '20261006'
DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
S4_SHA = 'e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0'
WANT_COMMON = 3247
WANT_EMPTY = 115
TRUTH_WORDS = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
SHOW = 3
S4 = None
D = None


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load(W, name, want, alias):
    p = os.path.join(W, name)
    with open(p, 'rb') as f:
        b = f.read()
    need(sha(b) == want, name + ' digest')
    spec = importlib.util.spec_from_file_location(alias, p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------------------------------------ identifiers
def nd_lists(path):
    """window id -> (slots, outside) as stored, for windows with a non-empty outside list (t1_seed's menu windows)."""
    out = {}
    with open(path, 'rb') as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            w, sl, ou = d['id'], tuple(d['slots']), tuple(d['outside'])
            d = None
            need(w not in out, 'NDPNet window repeated')
            if len(ou):
                out[w] = (sl, ou)
    return out


def wf_lists(z):
    """window id -> (non-empty slots, outs, empty slot count), for windows with at least one R action (wf_seed)."""
    rows, b7 = z[9], z[11]
    need(len(rows) == len(b7), 'WF rows against b7')
    out = {}
    for r, x in zip(rows, b7):
        slots, outs = r[0], r[1]
        keys = D.wf_expected(slots, outs)
        if any(k[0] == 'R' for k in keys):
            ids = tuple(k for k in slots if k is not None)
            need(x[0] not in out, 'WF window repeated')
            out[x[0]] = (ids, tuple(outs), len(slots) - len(ids))
    return out


def tname(v):
    return type(v).__name__


def irange(vals):
    xs = []
    for v in vals:
        try:
            xs.append(int(v))
        except (TypeError, ValueError):
            pass
    return '%d..%d' % (min(xs), max(xs)) if xs else 'none'


def describe(wid, nd, wf):
    """Structure of one window: identifiers only."""
    sl, ou = nd
    ids, outs = wf[0], wf[1]
    o = S4.oid
    Rn, On = {o(x) for x in sl[1:]}, {o(x) for x in ou}
    Rw, Ow = {o(x) for x in ids[1:]}, {o(x) for x in outs}
    s0n, s0w = o(sl[0]) if sl else 'none', o(ids[0]) if ids else 'none'
    Un, Uw = Rn | On | {s0n}, Rw | Ow | {s0w}
    toks = set(t for t in re.split(r'[^0-9A-Za-z]+', str(wid)) if t)
    return dict(
        s0_nd=s0n, s0_wf=s0w, s0_equal=int(s0n == s0w),
        roster_nd=len(Rn), roster_wf=len(Rw), outside_nd=len(On), outside_wf=len(Ow),
        roster_overlap=len(Rn & Rw), outside_overlap=len(On & Ow),
        nd_roster_in_wf_outside=len(Rn & Ow), nd_outside_in_wf_roster=len(On & Rw),
        union_nd=len(Un), union_wf=len(Uw), union_overlap=len(Un & Uw), union_equal=int(Un == Uw),
        roster_equal=int(Rn == Rw), outside_equal=int(On == Ow),
        s0_nd_in_wf=int(s0n in Uw), s0_wf_in_nd=int(s0w in Un),
        types_nd='/'.join(sorted({tname(x) for x in sl + ou})), types_wf='/'.join(sorted({tname(x) for x in ids + outs})),
        range_nd=irange(sl + ou), range_wf=irange(ids + outs), wf_empty_slots=wf[2],
        wid_has_s0_nd=int(s0n in toks), wid_has_s0_wf=int(s0w in toks))


def no_common(nd, wf):
    kn = set(S4.keys_of(('T1', nd[0], nd[1]), None))
    kw = set(S4.keys_of(('WF', wf[0], wf[1]), None))
    return not (kn & kw)


def analyse(ndm, wfm, canon_order):
    """Windows in both menus in canonical order; those with no common key; property violations."""
    common = [w for w in canon_order if w in ndm and w in wfm]
    empty, viol = [], 0
    for w in common:
        e = no_common(ndm[w], wfm[w])
        x = describe(w, ndm[w], wfm[w])
        viol += int(e != (x['roster_overlap'] == 0 or x['outside_overlap'] == 0))
        if e:
            empty.append((w, x))
    return common, empty, viol


COUNT_KEYS = ('s0_equal', 'roster_equal', 'outside_equal', 'union_equal', 's0_nd_in_wf', 's0_wf_in_nd',
              'wid_has_s0_nd', 'wid_has_s0_wf')


def summary(empty):
    lines = []
    n = len(empty)
    xs = [x for _, x in empty]
    ro0 = sum(1 for x in xs if x['roster_overlap'] == 0)
    oo0 = sum(1 for x in xs if x['outside_overlap'] == 0)
    both = sum(1 for x in xs if x['roster_overlap'] == 0 and x['outside_overlap'] == 0)
    uo0 = sum(1 for x in xs if x['union_overlap'] == 0)
    lines.append('K115_COUNTS windows=%d roster_overlap_zero=%d outside_overlap_zero=%d both_zero=%d '
                 'all_objects_overlap_zero=%d' % (n, ro0, oo0, both, uo0))
    lines.append('K115_FLAGS ' + ' '.join('%s=%d' % (k, sum(x[k] for x in xs)) for k in COUNT_KEYS))
    lines.append('K115_SIZES_EQUAL roster=%d outside=%d union=%d' % (
        sum(1 for x in xs if x['roster_nd'] == x['roster_wf']), sum(1 for x in xs if x['outside_nd'] == x['outside_wf']),
        sum(1 for x in xs if x['union_nd'] == x['union_wf'])))
    for k in ('roster_nd', 'outside_nd', 'outside_wf', 'roster_overlap', 'outside_overlap', 'nd_roster_in_wf_outside',
              'nd_outside_in_wf_roster', 'union_overlap', 'wf_empty_slots'):
        v = sorted(x[k] for x in xs)
        lines.append('K115_DIST %s min=%d median=%s max=%d' % (k, v[0], v[len(v) // 2], v[-1]) if v else
                     'K115_DIST %s none' % k)
    tp = {}
    for x in xs:
        tp[x['types_nd'] + '|' + x['types_wf']] = tp.get(x['types_nd'] + '|' + x['types_wf'], 0) + 1
    lines.append('K115_TYPES ' + ' '.join('%s=%d' % (k.replace('|', '_vs_'), v) for k, v in sorted(tp.items())))
    return lines


def window_line(w, x):
    return 'K115_W %s ' % w + ' '.join('%s=%s' % (k, x[k]) for k in x)


def show_line(w, nd, wf):
    o = S4.oid
    return ('K115_SHOW %s nd_slot0=%s nd_roster=%s nd_outside=%s wf_slot0=%s wf_roster=%s wf_outs=%s' % (
        w, o(nd[0][0]) if nd[0] else 'none', ','.join(o(v) for v in nd[0][1:]), ','.join(o(v) for v in nd[1]),
        o(wf[0][0]) if wf[0] else 'none', ','.join(o(v) for v in wf[0][1:]), ','.join(o(v) for v in wf[1])))


# ------------------------------------------------------------------------------------------------ selftest
def selftest():
    res = []
    o = S4.oid
    res.append(('oid: 12, "12", 12.0 map to one string; "a12" kept',
                o(12) == o('12') == o(12.0) == '12' and o('a12') == 'a12', ''))
    k = S4.keys_of(('T1', ('t', 'a', 'b'), ('x', 'y')), None)
    res.append(('T1 keys: roster x outside in stored order',
                k == [('R', 'a', 'x'), ('R', 'a', 'y'), ('R', 'b', 'x'), ('R', 'b', 'y')], str(k)))
    k2 = S4.keys_of(('WF', ('t', 'a', 'b'), ('x', 'y')), None)
    res.append(('WF keys: same layout', k2 == k, str(k2)))
    nd = (('t', 'a', 'b'), ('x', 'y'))
    cases = [(('t', 'a', 'b'), ('u', 'v'), True, 'outside disjoint'),
             (('t', 'c', 'd'), ('x', 'y'), True, 'roster disjoint'),
             (('t', 'c', 'a'), ('v', 'y'), False, 'one roster and one outside object shared (must fail)'),
             (('s', 'a', 'q'), ('x', 'z'), False, 'other slot 0, shared objects')]
    for ids, outs, want, name in cases:
        wf = (ids, outs, 0)
        e = no_common(nd, wf)
        x = describe('w_t', nd, wf)
        res.append(('no common key: ' + name, e == want and e == (x['roster_overlap'] == 0 or x['outside_overlap'] == 0),
                    str((e, x['roster_overlap'], x['outside_overlap']))))
    x = describe('scn_7_t', (('7', 'a', 'b'), ('x', 'y')), (('8', 'b', 'x'), ('a', 'y'), 2))
    res.append(('describe: overlaps, cross overlaps, slot 0, window id token',
                (x['s0_equal'], x['roster_overlap'], x['outside_overlap'], x['nd_roster_in_wf_outside'],
                 x['nd_outside_in_wf_roster'], x['union_overlap'], x['union_equal'], x['wid_has_s0_nd'],
                 x['wid_has_s0_wf'], x['wf_empty_slots'], x['range_nd']) == (0, 1, 1, 1, 1, 4, 0, 1, 0, 2, '7..7'),
                str(x)))
    ndm = {'w1': nd, 'w2': nd, 'w3': nd}
    wfm = {'w1': (('t', 'a', 'b'), ('x', 'y'), 0), 'w2': (('t', 'c'), ('x',), 0), 'w3': (('t', 'a'), ('z',), 0)}
    c, e, v = analyse(ndm, wfm, ['w3', 'w0', 'w1', 'w2'])
    res.append(('analyse: canonical order, two empty windows, no violation',
                c == ['w3', 'w1', 'w2'] and [w for w, _ in e] == ['w3', 'w2'] and v == 0, str((c, e, v))))
    return res


# ------------------------------------------------------------------------------------------------ run
def guard(out, W, cfg):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    files = {os.path.abspath(os.path.join(W, 'deep_02.py')), os.path.abspath(os.path.join(W, 'deep_sec4_01.py')),
             os.path.abspath(os.path.join(cfg['NDP_ROOT'], 'restricted', SEED, 'actions.jsonl')),
             os.path.abspath(D.wf_path(cfg['WF_ROOT'], SEED))}
    pre = tuple(pre)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened, files


def run(cfg, out):
    t0 = time.perf_counter()
    ndm = nd_lists(os.path.join(cfg['NDP_ROOT'], 'restricted', SEED, 'actions.jsonl'))
    print('LOADED NDPNet seed=%s menu_windows=%d seconds=%s' % (SEED, len(ndm), round(time.perf_counter() - t0, 1)),
          flush=True)
    z = D.wf_reduced(cfg['WF_ROOT'], SEED)
    canon = [x[0] for x in z[11]]
    wfm = wf_lists(z)
    z = None
    print('LOADED Wayformer seed=%s windows=%d menu_windows=%d seconds=%s' % (
        SEED, len(canon), len(wfm), round(time.perf_counter() - t0, 1)), flush=True)
    need(len(canon) == 5858 and len(set(canon)) == 5858, 'WF window list')
    need(set(ndm) <= set(canon), 'NDPNet menu windows inside the WF window list')
    common, empty, viol = analyse(ndm, wfm, canon)
    print('COMMON windows=%d want=%d' % (len(common), WANT_COMMON), flush=True)
    print('NO_COMMON_KEY windows=%d want=%d' % (len(empty), WANT_EMPTY), flush=True)
    print('PROPERTY no_common_key_equals_empty_roster_or_outside_overlap violations=%d' % viol, flush=True)
    need(len(common) == WANT_COMMON, 'common window count')
    need(len(empty) == WANT_EMPTY, 'no-common-key window count')
    need(viol == 0, 'property')
    lines = summary(empty)
    lines += [window_line(w, x) for w, x in empty]
    lines += [show_line(w, ndm[w], wfm[w]) for w, _ in empty[:SHOW]]
    with open(os.path.join(out, 'k115_windows.txt'), 'x', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    for ln in lines:
        print(ln, flush=True)
    print('DONE seconds', round(time.perf_counter() - t0, 1), flush=True)
    return 0


def main(argv):
    global S4, D
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha(f.read())
    print('PROGRAM', os.path.basename(__file__), me, 'python', sys.version.split()[0], flush=True)
    W = os.path.abspath(argv[1])
    D = load(W, 'deep_02.py', DEEP_SHA, 'deep02')
    S4 = load(W, 'deep_sec4_01.py', S4_SHA, 's4')
    S4.D = D
    print('LOADED_PROGRAMS deep_02', DEEP_SHA, 'deep_sec4_01', S4_SHA, flush=True)
    res = selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else info, flush=True)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    if argv[0] == 'selftest':
        return 0
    need(argv[0] == 'run', 'mode')
    out = os.path.abspath(argv[2])
    need(os.path.isdir(out) and not os.listdir(out), 'out folder empty')
    cfg = dict(D.CFG)
    opened, files = guard(out, W, cfg)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/womd_recv_v1/densetnt/__probe__',
                  '/home/thsxw/womd_recv_v1/densetnt_b_cl1308/__probe__',
                  os.path.join(cfg['DT_ROOT'], 'restricted', SEED, 'actions.jsonl'),
                  os.path.join(cfg['NDP_ROOT'], 'restricted', SEED, 'seed.json')):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', probe, flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    rc = run(cfg, out)
    recs = sorted(p for p in opened if p in files and not p.endswith('.py'))
    print('OPEN_CHECK opened=%d truth_word_paths=%d stream_paths=%d densetnt_or_autobot_paths=%d records=%s' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in TRUTH_WORDS)),
        sum(1 for p in opened if '/womd_recv_v1/' in p),
        sum(1 for p in opened if 'densetnt' in p.lower() or 'cl436_womd_reader' in p),
        ','.join(recs)), flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', str(e), flush=True)
        sys.exit(4)
    except Exception as e:
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        print('ERROR', type(e).__name__, ' < '.join('%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name)
                                                    for f in reversed(frames[-4:])), flush=True)
        sys.exit(1)
