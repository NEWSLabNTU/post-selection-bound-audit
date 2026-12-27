"""name: (what the change breaks, [(file, old text, new text), ...])"""
S, J, C, P, L, R, LAB, PRE = ('code/%s41.py' % x for x in ('seed', 'joint', 'common', 'parent', 'ledger', 'release', 'labels', 'prelabel'))
ACCESS = """            try:
                put(r.path('ACCESS', self.seed), wire(dict(
                    seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],
                    ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))
            except FileExistsError:
                raise Refused('attempt_consumed')
"""
M = {
 'none': ('nothing', []),
 # P2 the source opened before the access record
 'eager': ('the source object reads the truth file when it is made, before ACCESS',
           [(LAB, "        self.files, self.entry, self.used = files, entry['seeds'][str(seed)], []\n",
             "        self.files, self.entry, self.used = files, entry['seeds'][str(seed)], []\n        t = self.entry['truth']\n        self.early = files.get(t['path'], t['sha256'])\n"),
            (LAB, "np.load(BytesIO(self.files.get(t['path'], t['sha256'])), allow_pickle=False)", "np.load(BytesIO(self.early), allow_pickle=False)")]),
 'after_scan': ('ACCESS written after the whole scan and the annotations',
           [(S, ACCESS, ''), (S, "            self.y = y\n", ACCESS + "            self.y = y\n")]),
 'after_first': ('ACCESS written after the first window was read',
           [(S, ACCESS, ''), (S, "                t = np.array(t, dtype=np.float64)\n", "                if not i:\n" + ''.join('    ' + x + '\n' for x in ACCESS.splitlines()) + "                t = np.array(t, dtype=np.float64)\n")]),
 # P5
 'no_check': ('check_records40 not run, 0 assumed', [(S, "        k = 1 + len(list(self.r.admin.glob('CHECK_%d_*' % self.seed)))\n", "        return 0\n        k = 1 + len(list(self.r.admin.glob('CHECK_%d_*' % self.seed)))\n")]),
 'check_1_ok': ('a refusal of check_records40 taken as good', [(S, "            if rc in (0, 3):\n", "            if rc in (0, 1, 3):\n")]),
 'no_extra': ('check_extra40 not run, 0 assumed', [(J, "acceptance=p.returncode,", "acceptance=0,"), (J, "    p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_extra40.py'), str(folder)] + [\n        a for s in c.SEEDS for a in (str(r.path('HANDED', s)), ','.join(states[s]['folders']))], capture_output=True)\n", "    p = subprocess.CompletedProcess([], 0, b'not run\\n', b'')\n")]),
 'extra_1_ok': ('a refusal of check_extra40 taken as good', [(J, "    return 0 if p.returncode in (0, 2, 3) else 1\n", "    return 0\n"), (P, "read_json(p)['acceptance'] in (0, 2, 3)", "read_json(p)['acceptance'] in (0, 1, 2, 3)")]),
 # P3
 'ends_open': ('unfinished() not asked before the process goes on', [(S, "            while staged.unfinished(out):\n", "            while False:\n")]),
 'ends_open2': ('unfinished() not asked and a refusal taken as good', [(S, "            while staged.unfinished(out):\n", "            while False:\n"), (S, "            if rc in (0, 3):\n", "            if rc in (0, 1, 3):\n")]),
 # P4
 'again_nodigest': ('the reader does not compare the digest of a shard when F or C is opened again', [
     (L, "            raw, native_side = downstream.read_shard(self.files.get(a.root / row['file'], row['sha256']), row, self.items[i], self.selected[i], a.head)\n",
         "            if beside:\n                raw, native_side = downstream.read_shard(self.files.get(a.root / row['file'], row['sha256']), row, self.items[i], self.selected[i], a.head)\n            else:\n                self.files.get(a.root / row['file'], row['sha256']) if False else None\n                b = (a.root / row['file']).read_bytes()\n                raw, native_side = downstream.read_shard(b, dict(row, sha256=sha(b)), self.items[i], self.selected[i], a.head)\n")]),
 'files_nodigest': ('Files.get compares no digest', [(L, "        need(sha(data) == pin, 'file_digest')\n", "")]),
 # joint
 'offered_none': ('the joint step is told that no C was offered', [(J, "offered=c.SEEDS, paired=tables", "offered=(), paired=tables")]),
 'no_beside': ('beside() left out', [(J, "    staged.beside(result, parts, src.ids)\n", "    result.projection = result.profile = result.endpoint = None\n")]),
 'joint_no_C7': ('the C of one seed dropped in the joint step', [(J, "    result = staged.combined(", "    parts[c.SEEDS[1]].C = None\n    result = staged.combined(")]),
 # O and O_CERT
 'swap_O_binding': ('O and O_CERT exchanged in the binding', [(C, "O=a['O']['closed'], O_CERT=a['O_CERT']['closed'])", "O=a['O_CERT']['closed'], O_CERT=a['O']['closed'])")]),
 'swap_O_both': ('O and O_CERT receipts exchanged in the binding and in the sealed entry', [(C, "O=a['O']['closed'], O_CERT=a['O_CERT']['closed'])", "O=a['O_CERT']['closed'], O_CERT=a['O']['closed'])"),
                  (C, "O=a['O'], O_CERT=a['O_CERT'])))", "O=a['O_CERT'], O_CERT=a['O'])))")]),
 'swap_O_feed': ('F read beside O_CERT', [(L, "return self.feed(seed, 'F', 'O' if order else None)", "return self.feed(seed, 'F', 'O_CERT' if order else None)")]),
 # numbers
 'cv_other': ('the other constant velocity rule', [(L, "                cv = both[self.cv_rule]\n", "                cv = [v for k, v in both.items() if k != self.cv_rule][0]\n")]),
 'drop_C7': ('no C for 07 in the seed step', [(S, "        cert = NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))\n", "        cert = None if seed == 20261007 else NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))\n")]),
 'draws_F': ('the draws lie column by column', [(C, "        out[k:k + 100] = rng.integers(0, n, size=(100, n))\n    return out\n", "        out[k:k + 100] = rng.integers(0, n, size=(100, n))\n    return np.asfortranarray(out)\n")]),
 'draws_F_joint': ('the draws lie column by column in the joint step only', [(J, "    draws = c.registered(len(src.ids))\n", "    import numpy as np\n    draws = np.asfortranarray(c.registered(len(src.ids)))\n")]),
 'selected_none': ('no annotated agent in any window', [(S, "            self.selected = [frozenset(found[s]['selected']) if s in found else absent for s in src.ids]\n", "            self.selected = [frozenset() for s in src.ids]\n")]),
 'tol_swap': ('the two tolerances exchanged', [(S, "tuple(float(x) for x in doc['science']['tolerance'])", "tuple(float(x) for x in doc['science']['tolerance'][::-1])")]),
 'lexical_roster': ('lexical rank among the roster only', [(L, "rank = {w: k for k, w in enumerate(sorted(by, key=lambda x: x.encode('utf-8')))}", "rank = {w: k for k, w in enumerate(sorted(ids, key=lambda x: x.encode('utf-8')))}")]),
 'cuts_stage': ('the history cuts over the whole stage list', [(L, "self.cuts = tuple(items18_k31.history_tertile_cuts(r[3] for r in rows))", "self.cuts = tuple(items18_k31.history_tertile_cuts(r for r in stage))")]),
 'table_06': ('the correction table of 06 for every seed', [(S, "self.table = ledger41.table(src.files, doc['tables'][str(seed)], seed)", "self.table = ledger41.table(src.files, doc['tables']['20261006'], 20261006)")]),
 'labels_06': ('the labels of 06 for every seed', [(LAB, "entry['seeds'][str(seed)]", "entry['seeds']['20261006']")]),
 # parent
 'no_lock': ('no lock', [(P, "    with lock(r.admin / 'LOCK'):\n", "    with open(r.admin / 'LOCK', 'a+b'):\n")]),
 'goes_on': ('the parent goes on after a seed that failed', [(P, "            if rc:\n                return rc\n", "            if rc:\n                continue\n")]),
 'pre_no_C': ('prelabel does not read C', [(PRE, "    k = main.prelabel('MTR', beside(), src.ids)\n", "    k = f\n")]),
 'leak': ('a refusal text with a window name in it', [(C, "category=str(e) if isinstance(e, Refused) else 'none'", "category=str(e)")]),
 'consumed': ('a seed whose access exists is started again', [(P, "    need(not r.path('ACCESS', int(name)).exists(), 'attempt_consumed')\n", "")]),
}
M['after_first2'] = ('ACCESS written after the first window was read', [(S, ACCESS, ''), (S, "                t = np.array(t, dtype=np.float64)\n",
    "                if not i:\n" + ''.join('        ' + x + '\n' for x in ACCESS.splitlines()) + "                t = np.array(t, dtype=np.float64)\n")])
HOOK = ('rehearsal/hooks41.py', "            from store41 import need\n            need(False, 'digest')\n",
        "            b = bytearray(Path(path).read_bytes())\n            b[len(b) // 2] ^= 1\n            p = self.note.with_name('damaged_%s_%d.npz' % (Path(path).parent.parent.name, len(list(self.note.parent.glob('damaged_*')))))\n            p.write_bytes(bytes(b))\n            return self.inner.get(p, pin)\n")
M['hook'] = ('nothing in the programs; the hook gives the reader a file with one other byte', [HOOK])
M['hook_nodigest'] = ('the same hook, and Files.get compares no digest', [HOOK, M['files_nodigest'][1][0]])
M['tables_differ'] = ('nothing', [])
import ast
for k, (_, edits) in M.items():
    pass
M['order_any'] = ('any order is taken: digest of the HOLD and name of the action not compared', [(S, "if x['seed'] == self.seed and x['hold'] == sha(data) and x['action'] in allowed and x['by']:", "if x['seed'] == self.seed and x['by']:")])
M['twice'] = ('the label source is opened again when the stage is repeated', [(S, "        if self.y is None:\n            need(not self.opened, 'label_source_consumed')\n", "        if True:\n"),
    (S, "            except FileExistsError:\n                raise Refused('attempt_consumed')\n", "            except FileExistsError:\n                pass\n"), ])
M['value_leak'] = ('the mean error of the seed in the state line and in HANDED', [(S, "        c.say(step='seed', seed=self.seed, state='handed',", "        c.say(mean=float(np.mean(out.errors)), step='seed', seed=self.seed, state='handed',")])
