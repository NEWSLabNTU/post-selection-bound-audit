"""pad_s0.py (CL1182 section 3) out of the common part of pad_tail.py. usage: python -I -B make_s0.py"""
import hashlib
from pathlib import Path
head = Path("pad_tail.py").read_text(encoding="utf-8").split('out = open(dst, "x")\n')[0]
head = head.split('"""', 2)[2]
doc = '''"""CL1182 section 3, a measurement for the ruling: no registered check, replaces no stored result, no labels, no scoring.
All windows with 1 to 3 candidates and N1 rows. S0 was forwarded there in a first formal batch of 63, 94 or 125 rows (size "s0"); their N1 rows fill one batch of 31, 62 or 93 rows (size "registered").
  ZERO   S0 forwarded in a batch of each size (s0, registered, 128) against action 0 of the first formal batch: every output of every row equal bit for bit? largest differences
  POS    the rows of each of four positive arms, registered = alone in their batch; for size s0 and 128:  a filled with S0, first in the batch;  b filled with displaced rows of another arm;  c the same, last
         a = b = c bit for bit: at that size a row's output depends on that row alone. registered_against_a: how far the stored rows are from the filled ones
  VALID  the two exception windows (1276 formal, 4466 n2): row S0 in batches of 128 with n copies of the second action, the rest S0, first or last: its output and the number of valid agents of the batch;
         SWAP: the same number of valid agents, but companions of other values (the arm's displaced S0, 0.01 m)
No command-line arguments: LOOK_RUNTIME, LOOK_OUT from the environment, LOOK_STEP unused."""'''
tail = '''out = open(dst, "x")
adapter, ident, _ = z.build_real(runtime)
t0 = time.time()
say("PAD_START", {"checkpoint": ident["checkpoint_sha256"], "gpu": ident.get("gpu"), "utc": b.utc()})


def rep(arrays, n):
    return {f: np.repeat(arrays["s0_" + f][None], n, axis=0) for f in F}


def valid(x):
    return int(x["obj_trajs_mask"].reshape(len(x[F[0]]), x["obj_trajs_mask"].shape[1], -1).any(axis=2).sum())


done = 0
for k, item in enumerate(items):
    L = len(item["meta"]["cand_ids"])
    if not 1 <= L <= 3:
        continue
    meta, arrays, _, _ = b.load_window(inputs, item)
    s0, cand = ({f: arrays[p + f] for f in F} for p in ("s0_", "cand_"))
    actions = b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])
    m, n = len(actions), 31 * L
    assert m == 32 + 31 * L and n < m < 128
    ref = cut(forward(b.editor.build_actions(s0, cand, actions), arrays, meta), 0, 1)
    res = {}
    for name, size in (("s0", m), ("registered", n), ("128", 128)):
        many = {q: np.repeat(ref[q], size, axis=0) for q in KEYS}
        got = forward(rep(arrays, size), arrays, meta)
        res[name] = dict(apart(got, many), rows=size, equal_rows=same(got, many))
    say("ZERO", {"ordinal": k, "candidates": L, "sizes": res})
    xs = [c.registered_batch(kind, s0, b.noise_tries(kind, meta, idx), 0, n, float(c.AMP_TEXT[idx]))[0] for kind, idx in ARMS]
    for i, (kind, idx) in enumerate(ARMS):
        x, other = xs[i], xs[(i + 1) % len(ARMS)]
        reg = forward(x, arrays, meta)
        for name, size in (("s0", m), ("128", 128)):
            fill = pick(other, np.arange(size - n)[::-1] % n)
            a = cut(forward(join(x, rep(arrays, size - n)), arrays, meta), 0, n)
            bb, cc = cut(forward(join(x, fill), arrays, meta), 0, n), cut(forward(join(fill, x), arrays, meta), size - n, size)
            say("POS", {"ordinal": k, "candidates": L, "kind": kind, "amplitude_m": float(c.AMP_TEXT[idx]), "size": name, "rows": n, "a_equals_b": same(a, bb), "a_equals_c": same(a, cc),
                        "registered_equals_a": same(reg, a), "registered_against_a": apart(reg, a)})
    done += 1
for k, name in ((1276, "formal"), (4466, "n2")):
    meta, arrays, _, _ = b.load_window(inputs, items[k])
    moved = b.n2_perturb(meta, arrays, 0, 0.01)[0]
    use, alt = (arrays, moved) if name == "formal" else (moved, arrays)
    lists = []
    for u in (use, alt):
        u0, uc = ({f: u[p + f] for f in F} for p in ("s0_", "cand_"))
        lists.append(b.editor.build_actions(u0, uc, b.editor.enumerate_actions(meta["slot_ids"], meta["cand_ids"])))
    two, oth = lists
    take = lambda x, j, n: pick(x, np.full(n, j))
    base = None
    for q in sorted({*range(0, 128, 8), 1, 2, 3, 4, 5, 6, 12, 62, 63, 64, 65, 126, 127}):
        for how, x, at in (("first", join(take(two, 0, 1), take(two, 0, 127 - q), take(two, 1, q)), 0), ("last", join(take(two, 1, q), take(two, 0, 127 - q), take(two, 0, 1)), 127),
                           ("swap", join(take(two, 0, 1), take(oth, 0, 127 - q), take(oth, 1, q)), 0)):
            got = cut(forward(x, arrays, meta), at, at + 1)
            base = got if base is None else base
            say("VALID", dict(apart(got, base), ordinal=k, kind=name, how=how, second_action_rows=q, valid_agents=valid(x), equal=same(got, base) == 1))
say("PAD_END", dict(SPENT, windows=done, seconds=round(time.time() - t0, 1), utc=b.utc()))
'''
t = doc + head + tail
Path("pad_s0.py").write_bytes(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), "pad_s0.py")
