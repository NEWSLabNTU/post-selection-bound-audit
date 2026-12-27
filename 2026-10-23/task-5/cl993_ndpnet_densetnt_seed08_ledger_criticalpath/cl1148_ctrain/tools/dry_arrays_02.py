"""CL1148: ego_arrays.arrays(...) as the full run calls it, for the roots i mod n, with the writers replaced by counters. Counts, PASS/FAIL and, for the first root, the digest of the arrays. Part 0 also runs the cases in which the check must fail."""
import contextlib, hashlib, io, os, sys
from collections import Counter
import numpy as np
C = '/home/thsxw/cl1148_ctrain/diag/code_06'; sys.path[:0] = [C, '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, dense_input as D, ego_arrays as E
assert D.__file__.startswith(C) and E.__file__.startswith(C)
i, n = int(sys.argv[1]), int(sys.argv[2]); roots = E.all_roots(); lists, _ = E.member_lists(roots); tot = Counter(); saved = []
digest = lambda a: hashlib.sha256(b''.join(k.encode() + np.ascontiguousarray(a[k]).tobytes() for k in sorted(a))).hexdigest()
L.save_npz = lambda p, **a: (saved.append(len(a['sdc'])), digest(a))[1]; L.save_json = lambda p, d: saved.append(d); L.finished = lambda p: False
keep, lim = D.agents_equal, E.point_limit
def counted(item, rec, c):
    a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; v, s = D.pack_states(item, len(k)); d = size & ~v; p = size[:, 1:] & size[:, :-1]; seen = (p != a['valid_mask'][k, 1:21].numpy()).any(1)
    tot['records'] += 1; tot['actors'] += len(k); tot['actors_invalid_with_size'] += int(d.any(1).sum()); tot['frames_invalid_with_size'] += int(d.sum()); tot['records_invalid_with_size'] += bool(d.any()); tot['centre_invalid_with_size'] += bool(d[0].any()); tot['records_only_the_pack_shows_it'] += bool((d.any(1) & ~seen).any()); tot['actors_negative_size'] += int((s < 0).any((1, 2)).sum())
    return keep(item, rec, c)
def limit(e): x = lim(e); tot['records_limit_over_2mm'] += x > 2e-3; tot['largest_limit_um'] = max(tot['largest_limit_um'], int(x * 1e6) + 1); return x
D.agents_equal, E.point_limit = counted, limit
for r in roots[i::n]:
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): E.arrays(r, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
        print('ROOT_OK', r, flush=True)
    except SystemExit as e:
        print('BAD', r, 'exit', e.code, [x for x in b.getvalue().splitlines() if 'FAIL' in x or 'STOP' in x], flush=True)
print('PART', i, 'roots', len(roots[i::n]), ' '.join(f'{k} {v}' for k, v in sorted(tot.items())), 'selected', sum(d['selected'] for d in saved if isinstance(d, dict)), flush=True)
if i == 0:
    D.agents_equal = keep; r = 'training-00008'; con = E.db(L.PACKS / f'{r}.sqlite'); odd = plain = None
    old = dict(np.load('/mnt/renegade/thsxw/cl1148_ctrain/trial_03/common/training-00008.npz')); got = []
    L.save_npz = lambda p, **a: (got.append(digest(a)), 'DRY')[1]
    with contextlib.redirect_stdout(io.StringIO()): E.arrays(r, 66, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
    print('CASE trial_arrays_same_bits', 'PASS' if got == [digest(old)] else 'WRONG', flush=True)
    for sid, rec in E.scenes(r):
        c = rec['sdc_id']
        if c not in lists[r][sid]: continue
        a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; it = D.read_item(con, sid, c); v, _ = D.pack_states(it, len(k)); t = (v != size).any(1)
        if t.any() and odd is None: odd = (it, rec, c, int(np.flatnonzero(t)[0]), v)
        if not t.any() and plain is None and v.all(1).any() and len(k) > 3: plain = (it, rec, c, int(np.flatnonzero(v.all(1))[-1]), v)
        if odd and plain: break
    def case(name, want, pick, change):
        it, rec, c, actor, v = pick; it = dict(it); it['matrix'] = it['matrix'].copy(); change(it['matrix'], actor, v); g = D.agents_equal(it, rec, c); print('CASE', name, 'PASS' if g == want else 'WRONG', 'returned', g, flush=True)
    def drop(m, q, t):                                          # frame t of this actor written as invalid in every row that holds it
        if t < 20: m[q * 20 + t, :7] = 0
        if t > 0: m[q * 20 + t - 1, 20:27] = 0
    last = lambda v, q: int(np.flatnonzero(v[q])[-1])
    def bit(col):
        def f(m, q, v): t = last(v, q) - 1; m[q * 20 + t, col] = np.nextafter(m[q * 20 + t, col], np.float32(99))
        return f
    def fill(m, q, v): t = int(np.flatnonzero(~v[q])[0]); m[q * 20 + t, :7] = m[q * 20 + last(v, q) - 1, :7]
    for name, pick in (('odd_record', odd), ('plain_record', plain)):
        case(name + '_unchanged', True, pick, lambda m, q, v: None); case(name + '_one_bit_position', False, pick, bit(1)); case(name + '_one_bit_length', False, pick, bit(2)); case(name + '_one_bit_heading', False, pick, bit(4))
        case(name + '_valid_frame_dropped', False, pick, lambda m, q, v: drop(m, q, last(v, q)))
    case('odd_record_invalid_frame_written_as_valid', False, odd, fill)
    e = dict(pos=np.zeros((81, 2), np.float32)); near = lim(e); e['pos'][30] = (5724.7, 236523.0); far = lim(e); print('CASE limit_near_and_far', 'PASS' if near == 2e-3 and 0.0078 < far < 0.0082 else 'WRONG', near, round(far, 6))
    D.agents_equal = keep; L.save_npz = lambda p, **a: 'DRY'
    for name, kw in (('future_one_frame_late', dict(shift=1)), ('axes_exchanged', dict(swap=True))):
        try:
            with contextlib.redirect_stdout(io.StringIO()): E.arrays('training-00885', lists=lists, out=L.HOME / 'tmp_diag/dry_out', **kw)
            print('CASE', name, 'WRONG', flush=True)
        except SystemExit as e: print('CASE', name, 'PASS' if e.code == 8 else 'WRONG', 'exit', e.code, flush=True)
