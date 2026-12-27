"""CL1148: ego_arrays.arrays(...) as the full run calls it, for the roots i mod n, with the writers replaced by counters. Prints counts and PASS/FAIL only. Part 0 also runs the cases in which the check must fail."""
import contextlib, io, os, sys
from collections import Counter
import numpy as np
sys.path[:0] = ['/home/thsxw/cl1148_ctrain/diag/code_05', '/home/thsxw/cl1148_ctrain/code']
import ctrain_lib as L, dense_input as D, ego_arrays as E
assert D.__file__.startswith('/home/thsxw/cl1148_ctrain/diag/code_05'), D.__file__
i, n = int(sys.argv[1]), int(sys.argv[2]); roots = E.all_roots(); lists, _ = E.member_lists(roots); tot = Counter(); saved = []
L.save_npz = lambda p, **a: (saved.append((str(p), {k: v.shape for k, v in a.items()})), 'DRY')[1]; L.save_json = lambda p, d: saved.append((str(p), d)); L.finished = lambda p: False
keep = D.frame_validity
def counted(item, size, mask):
    v = keep(item, size, mask); tot['actors'] += len(size); tot['records'] += 1
    if v is None: tot['refused'] += 1; return v
    o = (v != size).any(1); tot['actors_with_sized_invalid_frames'] += int(o.sum()); tot['frames'] += int((v != size).sum()); tot['records_touched'] += bool(o.any()); tot['centre_touched'] += bool(o[0])
    p = v[:, 1:] & v[:, :-1]; assert (p == mask[:, 1:]).all(); alone = v.copy(); alone[:, 1:] &= ~v[:, :-1]; alone[:, :-1] &= ~v[:, 1:]; tot['single_frames_not_covered_by_mask'] += int(alone[o].sum())
    return v
D.frame_validity = counted
for r in roots[i::n]:
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b): E.arrays(r, lists=lists, out=L.HOME / 'tmp_diag/dry_out')
        print('ROOT_OK', r, flush=True)
    except SystemExit as e:
        print('BAD', r, 'exit', e.code, [x for x in b.getvalue().splitlines() if 'FAIL' in x or 'STOP' in x], flush=True)
print('PART', i, 'roots', len(roots[i::n]), ' '.join(f'{k} {v}' for k, v in sorted(tot.items())), 'selected', sum(d['selected'] for _, d in saved if 'selected' in d and 'root' in d), flush=True)
if i == 0:
    D.frame_validity = keep; r = 'training-00008'; con = E.db(L.PACKS / f'{r}.sqlite'); odd = plain = None
    for sid, rec in E.scenes(r):
        c = rec['sdc_id']
        if c not in lists[r][sid]: continue
        a = rec['agent']; ids = a['id'].tolist(); k = [ids.index(q) for q in rec['ranks'][c][:32]]; size = a['length'][k].numpy() > 0; it = D.read_item(con, sid, c); v = keep(it, size, a['valid_mask'][k, :21].numpy()); t = (v != size).any(1)
        if t.any() and odd is None: odd = (it, rec, c, int(np.flatnonzero(t)[0]), v)
        if not t.any() and plain is None and v.all(1).any() and len(k) > 3: plain = (it, rec, c, int(np.flatnonzero(v.all(1))[-1]), v)
        if odd and plain: break
    def case(name, want, pick, change):
        it, rec, c, actor, v = pick; it = dict(it); it['matrix'] = it['matrix'].copy(); change(it['matrix'], actor, v); got = D.agents_equal(it, rec, c); print('CASE', name, 'PASS' if got == want else 'WRONG', 'returned', got, flush=True)
    def drop(m, actor, v, t):                                  # frame t of this actor written as invalid in every row that holds it
        if t < 20: m[actor * 20 + t, :7] = 0
        if t > 0: m[actor * 20 + t - 1, 20:27] = 0
    last = lambda v, q: int(np.flatnonzero(v[q])[-1])
    case('odd_record_unchanged', True, odd, lambda m, q, v: None); case('plain_record_unchanged', True, plain, lambda m, q, v: None)
    case('odd_actor_valid_frame_dropped', False, odd, lambda m, q, v: drop(m, q, v, last(v, q))); case('plain_actor_valid_frame_dropped', False, plain, lambda m, q, v: drop(m, q, v, 10))
    def bit(m, q, v): t = last(v, q) - 1; m[q * 20 + t, 1] = np.nextafter(m[q * 20 + t, 1], np.float32(99))
    case('odd_actor_one_bit', False, odd, bit); case('plain_actor_one_bit', False, plain, bit)
    def fill(m, q, v): t = int(np.flatnonzero(~v[q])[0]); s = m[q * 20 + last(v, q) - 1, :7].copy(); m[q * 20 + t, :7] = s
    case('odd_actor_invalid_frame_written_as_valid', False, odd, fill)
