"""v3 -> v4 source edits (each replacement must match exactly once)."""
import os
B = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'code')


def edit(name, pairs):
    p = os.path.join(B, name)
    s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        if s.count(a) != 1:
            raise SystemExit('%s: %d matches for %r' % (name, s.count(a), a[:70]))
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    print(name, len(pairs))


# ------------------------------------------------------------------ pool: queued requests never fill the pipe
edit('wmo_pool.py', [
    ("import select\nimport subprocess\n", "import json\nimport select\nimport subprocess\n"),
    ("class ForwardPool:\n", "PIPE_SAFE = 32768                                            # half of the default 64 KiB pipe\n\n\nclass ForwardPool:\n"),
    ("        self._next = 0\n\n    # ----", "        self._next = 0\n        self.pipe_bytes = PIPE_SAFE\n\n    # ----"),
    ("                pending.append((self._next, tag, pos, seeds))\n",
     "                pending.append((self._next, tag, pos, seeds))\n"
     "                size[self._next] = 96 + len(json.dumps(seeds, separators=(',', ':')))\n"),
    ("        done = False\n        while True:\n", "        done = False\n        size = {}                                            # request id -> bytes on the pipe\n        while True:\n"),
    ("                for rid, _, pos, seeds in pending[sent:]:\n",
     "                for rid, _, pos, seeds in pending[sent:]:\n"
     "                    # the child reads nothing while it writes a reply: what waits behind the request in work must fit\n"
     "                    # into the pipe, otherwise both sides block for ever (v3 had no such limit)\n"
     "                    if sent and sum(size[x[0]] for x in pending[1:sent]) + size[rid] > self.pipe_bytes:\n"
     "                        break\n"),
    ("            pending.pop(0)\n", "            size.pop(pending.pop(0)[0])\n"),
])

# ------------------------------------------------------------------ core: k = 1 through the k >= 2 scorer; sign tests
edit('wmo_core.py', [
    ("    def __init__(self, seed_index, dev, X, acts, Y0, y, per_fold_s, lexical):\n",
     "    def __init__(self, seed_index, dev, X, acts, Y0, y, per_fold_s, lexical, flip=None):\n"),
    ("        per_fold_s: stored choices of S(F0): [{'outer_fold', 'chosen': {'alpha', 'lam', 'tau'}}].\"\"\"\n",
     "        per_fold_s: stored choices of S(F0): [{'outer_fold', 'chosen': {'alpha', 'lam', 'tau'}}].\n"
     "        flip: rehearsal only, a deliberate sign error (FLIPS); the label process refuses it outside stand-in mode.\"\"\"\n"
     "        if flip not in FLIPS:\n            raise CheckStop('unknown sign test')\n        self.flip = flip\n"),
    ("        self.E = E = Y0 - y                                                    # arms.py:153\n",
     "        self.E = E = Y0 - y                                                    # arms.py:153\n"
     "        if flip == 'error':\n            self.E = E = -E\n"),
    ("        del tables\n", "        del tables\n        if flip == 'baseline':\n            self.Rout = -self.Rout\n"),
    ("            raise CheckStop('S0 row')\n",
     "            raise CheckStop('S0 row')\n        if self.flip == 'displacement':\n            Y = 2.0 * Y[0] - Y                                                 # every displacement reversed, S0 kept\n"),
    ("    def s_combo(self, k, kk):\n",
     "    def k1_arm(self):\n"
     "        \"\"\"The k = 1 decision-time arm through the same job, key and scoring path as k = 2, 3, 5.  One action is the\n"
     "        stored ledger row (need_keys is empty), never a new forward.  Returns (totals, rows, forwards asked for).\"\"\"\n"
     "        sc, row, asked = Scores(self.n), np.full(self.n, -1, dtype=np.int64), 0\n"
     "        v = sc.arm('S_1')[0]\n"
     "        for k in self.r_idx:\n"
     "            k = int(k)\n"
     "            jobs = decision_jobs(self, k, (1,))\n"
     "            asked += len(need_keys(jobs))\n"
     "            sc.score(self, k, jobs, {})\n"
     "            if jobs:\n"
     "                row[k] = jobs[0][3][0]\n"
     "        return self.Gc + v, row, asked\n\n"
     "    def s_combo(self, k, kk):\n"),
    ("def decision_jobs(st, k):\n    \"\"\"[(arm, draw, key, ledger rows)] of S_2, S_3, S_5 at scene k.\"\"\"\n",
     "def decision_jobs(st, k, ks=KS):\n    \"\"\"[(arm, draw, key, ledger rows)] of S_2, S_3, S_5 at scene k.\"\"\"\n"),
    ("    _, _, swr, _ = st.menu(k)\n    out = []\n    for kk in KS:\n", "    _, _, swr, _ = st.menu(k)\n    out = []\n    for kk in ks:\n"),
    ("        Y, _ = st.acts[k]\n        ep = None\n", "        Y = st.menu(k)[0]\n        ep = None\n"),
    ("                yt, w = Y[0] - st.Rout[k], 1.0\n",
     "                yt, w = Y[0] - (-st.Rout[k] if st.flip == 'scorer' else st.Rout[k]), 1.0\n"),
    ("DONOR_STREAM = ", "FLIPS = (None, 'baseline', 'error', 'displacement', 'scorer')\nDONOR_STREAM = "),
])

# ------------------------------------------------------------------ label process
edit('wmo_label.py', [
    ("  C  refit r-hat with the stored alpha; S(F0) must equal the registered per-scene values bit for bit (design section 4,\n     second check); S_k",
     "  C  refit r-hat with the stored alpha; S(F0) and the k = 1 arm (ledger rows, scored by the code of k = 2, 3, 5) must\n     equal the registered per-scene values bit for bit (design section 4, second check); S_k"),
    ("    \"\"\"The running child against the ledger on a few scenes per seed, before any label is opened.\"\"\"\n    import cl1005_core as M\n    from wmo_free import singles\n",
     "    \"\"\"The running child against the ledger on a few scenes per seed, before any label is opened: all actions of the\n"
     "    scene in the ledger's own layout (one request per scene, batches of 128; supplement CL1020-33).\"\"\"\n    from wmo_free import all_keys, compare\n"),
    ("    worst = [0.0]\n\n    def jobs():\n        for p in pos:\n            acts = singles(I.metas[I.cache.ids[p]])\n"
     "            yield acts, p, {s: [M.combo_key((o,), ()) if t == 1 else (M.combo_key((), ((o, i),)) if t == 2 else M.combo_key())\n"
     "                                for t, o, i in acts] for s in U.SEEDS}\n\n    def deliver(acts, p, res):\n        for s in U.SEEDS:\n",
     "    worst, same, count = [0.0], [0], [0]\n\n    def jobs():\n        for p in pos:\n"
     "            yield p, p, {s: all_keys(*I.actions(s, I.cache.ids[p])) for s in U.SEEDS}\n\n    def deliver(_t, p, res):\n        for s in U.SEEDS:\n"),
    ("            arrays, kind = I.actions(s, I.cache.ids[p])\n            o_l, i_l = np.asarray(arrays['o_slot']).astype(int), np.asarray(arrays['i_index']).astype(int)\n"
     "            traj, probs = res[str(s)]\n            for j, (t, o, i) in enumerate(acts):\n"
     "                r = int(np.flatnonzero((kind == t) & (o_l == o) & (i_l == i))[0])\n"
     "                worst[0] = max(worst[0], float(np.max(np.abs(traj[j].astype(np.float64) - arrays['traj'][r].astype(np.float64)))))\n"
     "                if int(np.argmax(probs[j])) != int(arrays['top1'][r]):\n"
     "                    raise U.Refused('warm-up: Top-1 differs from the ledger')\n",
     "            c = compare(*res[str(s)], I.actions(s, I.cache.ids[p])[0])\n"
     "            worst[0] = max(worst[0], c['xy']); same[0] += int(c['bitwise']); count[0] += 1\n"
     "            if c['top1_changes']:\n"
     "                raise U.Refused('warm-up: Top-1 differs from the ledger')\n"),
    ("    return {'scenes': len(pos), 'max_abs_xy_m': worst[0]}\n",
     "    return {'scenes': len(pos), 'scene_seeds': count[0], 'bitwise': same[0], 'max_abs_xy_m': worst[0], 'layout': 'all actions, batches of 128'}\n"),
    ("prod[s]['per_fold_S'], I.mapping['lexical'])\n            tot, row = st[s].select_decision()\n",
     "prod[s]['per_fold_S'], I.mapping['lexical'], R.test.get('flip'))\n            tot, row = st[s].select_decision()\n            tot1, row1, asked1 = st[s].k1_arm()\n"),
    ("                         'S_F0_action_row_identical': bool(np.array_equal(row, prod[s]['S_row']))}\n",
     "                         'S_F0_action_row_identical': bool(np.array_equal(row, prod[s]['S_row'])),\n"
     "                         'k1_arm_total_bitwise': bool(np.array_equal(tot1, prod[s]['S'])),\n"
     "                         'k1_arm_action_row_identical': bool(np.array_equal(row1, prod[s]['S_row'])),\n"
     "                         'k1_arm_no_forward': asked1 == 0}\n"),
])
