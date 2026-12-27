"""The changes the new source needs in the other modules, made in my own copy only. Every old text must be there exactly once."""
from pathlib import Path

C = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/final_read/labels/new')
EDITS = {
    'ledger41.py': [
        ("        self.fixed = self.history = None\n", "        self.fixed = self.history = self.center = None\n"),
        ("        root, kept, cvs, differ = Path(self.inputs['npz_root']), [], [], 0\n",
         "        root, kept, centers, cvs, differ = Path(self.inputs['npz_root']), [], [], [], 0\n"),
        ("                    h, seen, cand = z['s0_obj_trajs'], z['s0_obj_trajs_mask'], z['cand_obj_trajs_mask']\n",
         "                    h, seen, cand, center = z['s0_obj_trajs'], z['s0_obj_trajs_mask'], z['cand_obj_trajs_mask'], z['w_center_objects_world']\n"),
        ("                need(seen[0, 20], 'history_ego_not_current')\n",
         "                need((center.dtype, center.shape) == (np.float32, (10,)) and np.isfinite(center).all(), 'history_shape')\n"
         "                need(seen[0, 20], 'history_ego_not_current')\n"),
        ("            kept.append((h, seen))\n", "            kept.append((h, seen))\n            centers.append(center)\n"),
        ("        self.history, self.cv, self.cv_rules_differ = kept, cvs, int(differ)\n",
         "        self.history, self.center, self.cv, self.cv_rules_differ = kept, centers, cvs, int(differ)\n")],
    'seed41.py': [
        ("        self.source = labels41.attach(r.rel, src.files, self.seed)\n",
         "        rows = labels41.rows(src)\n        self.source = labels41.attach(r.rel, src.files, self.seed, rows)\n"),
        ("        for i, (sid, valid, t) in enumerate(self.source.scan([dict(scenario_id=f.sid, sdc_id=f.ego, superset_index=src.origin[i]) for i, f in enumerate(src.fixed)])):\n",
         "        for i, (sid, valid, t) in enumerate(self.source.scan(rows)):\n"),
        ("        self.scanned = y\n",
         "        self.scanned = y\n"
         "        if hasattr(self.source, 'fit'):                  # of the past alone: how far the source's own histories are from those the model was fed\n"
         "            c.say(step='seed', seed=self.seed, state='labels scanned', **dict(self.source.fit, largest=int(np.ceil(1e9 * self.source.fit['largest'])), unit='nm'))\n")],
    'prelabel41.py': [
        ("    labels41.attach(rel, src.files, seed).ready()\n", ""),
        ("    src.histories()\n    src.open(seed)\n",
         "    src.histories()\n    labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()\n    src.open(seed)\n")],
    'release41.py': [
        ("def check(path, expected, *,", "def converted_entry(x):\n"
         "    \"\"\"The form of labels41.Converted's entry, one for the three seeds; its paths, never looked at.\"\"\"\n"
         "    keys(x, ('kind', 'converted_root', *FIRST_READ), 'labels')\n"
         "    for k in FIRST_READ:\n"
         "        keys(x[k], PAIR, 'pair_keys')\n"
         "    return [absolute(x['converted_root']), *(absolute(x[k]['path']) for k in FIRST_READ)]\n\n\n"
         "FIRST_READ = dict(                                                       # what the Wayformer first read opened\n"
         "    bindings='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588', annotations='d093def887f4a9813ce99c6b21e2ce30a4eedaab6ee50360077c9e8baec6065c',\n"
         "    proto='fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843')\n"
         "ENTRY = {'made-up': label_entry, 'womd-converted': converted_entry}      # what a rehearsal may name; a real release only what is in ATTACHED\n\n\n"
         "def check(path, expected, *,"),
        ("        need(d['labels']['kind'] == 'made-up', 'labels')\n", "        need(d['labels']['kind'] in ENTRY, 'labels')\n"),
        ("for p in used + label_entry(d['labels'])), 'outside_rehearsal')", "for p in used + ENTRY[d['labels']['kind']](d['labels'])), 'outside_rehearsal')"),
        ("        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)\n",
         "        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)\n"
         "        need(all(d['labels'][k]['sha256'] == v for k, v in FIRST_READ.items()), 'labels')\n")]}
for name, edits in EDITS.items():
    s = (C / 'code_before' / name).read_bytes().decode('utf-8')
    crlf = '\r\n' in s
    s = s.replace('\r\n', '\n')
    for old, new in edits:
        assert s.count(old) == 1, (name, s.count(old), old[:70])
        s = s.replace(old, new)
    (C / 'code' / name).write_bytes((s.replace('\n', '\r\n') if crlf else s).encode('utf-8'))
    print(name, len(edits), 'edits, crlf', crlf)
