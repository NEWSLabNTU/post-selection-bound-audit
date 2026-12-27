from pathlib import Path
Q = Path(__file__).resolve().parents[2]
def edit(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit(Q / 'rehearsal/makeup41.py', [
("""  - FEWER: these windows (no candidates) lose neighbours: slots, rows, objects, masks. The last window has no neighbour and no annotation.
""", """  - FEWER: these windows (no candidates) lose neighbours: slots, rows, objects, masks. The last window has no neighbour and no annotation.
  - ONE: one window per outer fold loses its second candidate. With 33 candidates in two windows only, the training windows without the folds of
    both would all have the same number of candidates; that column is then constant but for rounding, and the two fits of the registered
    program part (seen on d.window() itself, records/makeup41/const1_before.txt and tau1.txt).
"""),
("""MOVED = 6
""", """MOVED = 6
ONE = {max(i for i in range(LARGE, d.n - 3) if independent.fold(d.ids[i]) == f and i not in (MOVED, *d.FEW)) for f in range(5)}
"""),
("""        slots, outs = list(m.slots[:k + 1]) + [None] * (31 - k), list(m.outs)
        inside, outside = list(m.stage['context'][:k]), list(m.stage['outside'])
""", """        slots, outs = list(m.slots[:k + 1]) + [None] * (31 - k), list(m.outs)[:1 if i in ONE else None]
        inside, outside = list(m.stage['context'][:k]), list(m.stage['outside'][:len(outs)])
        keep = [j for j, t in enumerate(m.physical) if t[1] <= k and t[2] < len(outs)]
        need([m.physical[j] for j in keep] == native.menu(slots, outs))
"""),
("k=k, menu=native.menu(slots, outs),", "k=k, menu=native.menu(slots, outs), keep=keep,"),
("            need((m.sid, list(m.outs)) == (f.sid, f.outs))\n            cert, n = self.certificate(seed, i, raw), len(f.menu)\n            F, C = ledger(raw, f.menu), ledger(cert, f.menu)\n",
 "            need(m.sid == f.sid)\n            F, C = (ledger(x, f.menu, f.keep) for x in (raw, self.certificate(seed, i, raw)))\n"),
("""def ledger(raw, menu):
    n = len(menu)
    p, q, k = raw['probs'][:n].astype(np.float32), np.array(raw['traj'][:n], np.float32), np.array(raw['kept_ids'][:n], np.int64)
""", """def ledger(raw, menu, keep):
    n = len(menu)
    p, q, k = raw['probs'][keep].astype(np.float32), np.array(raw['traj'][keep], np.float32), np.array(raw['kept_ids'][keep], np.int64)
"""),
("raw['top1'][:n]))", "raw['top1'][keep]))")])
edit(Q / 'records/makeup41/test1.py', [
("        n, k = len(tw.m.physical), occ[i]\n", "        n, k = len(tw.m.physical), occ[i]\n        keep = [j for j, t in enumerate(W.physical) if t[1] <= k and t[2] < L[i]]\n"),
("np.asarray(made_raw[f][:n], np.float32) == raw[f]", "np.asarray(made_raw[f][keep], np.float32) == raw[f]"),
("np.array_equal(np.asarray(made_raw[f][:n]), raw[f])", "np.array_equal(np.asarray(made_raw[f][keep]), raw[f])"),
("(sorted(k for k in occ if k < 31), occ.count(0), L.count(0), L.count(33)), ([0, 5], 1, 3, 2))", "(sorted(k for k in occ if k < 31), occ.count(0), L.count(0), L.count(33), L.count(1)), ([0, 5], 1, 3, 2, 5))")])
edit(Q / 'records/makeup41/const1.py', [("import main, native, independent", "import main, native, independent, three_r3")])
print('done')
