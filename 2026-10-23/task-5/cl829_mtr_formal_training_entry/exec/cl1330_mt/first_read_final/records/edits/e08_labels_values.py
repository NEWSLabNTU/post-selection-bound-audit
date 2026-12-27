"""Edit 8: the label source (the reader's labels41.py, tried on made-up scenes), with the closing of the module that edit 7 brought; and the three
values the dispatch fixes: cv_rule, annotation_absent (as the Wayformer main.py:38-39 writes it), tolerances only as numbers of the release."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]


def change(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))


# --- the module of the sources: the new classes, and what edit 7 put into the old module
old = (R / 'code/labels41.py').read_text('utf-8')
new = (R / 'records/edits/labels41_reader.py').read_bytes().decode('utf-8').replace('\r\n', '\n')
a, b = old.index('class Called(BaseException)'), old.index('class MadeUp:')
block = old[a:b]
for x, y in (("The caller writes the access record before scan(). A new source is a class here, its name in KINDS, and in release41.ATTACHED a function that\nchecks the form of the release's entry and gives its paths.\"\"\"",
              "The caller writes the access record before scan(). A new source is a class here, its name in KINDS, and in release41.ATTACHED a function that\nchecks the form of the release's entry and gives its paths.\n"
              "A run of the label-free pass alone has no source: attach() refuses its release, and close() shuts this module for the rest of the process.\"\"\""),
             ("def rows(src):", block + "def rows(src):"),
             ("    kind = rel.doc['labels']['kind']\n", "    need(not rel.free, 'label_source_in_a_label_free_run')\n    kind = rel.doc['labels']['kind']\n")):
    assert new.count(x) == 1, x[:60]
    new = new.replace(x, y)
(R / 'code/labels41.py').write_text(new, 'utf-8', newline='\n')

change('code/ledger41.py',
 ("        self.fixed = self.history = None\n", "        self.fixed = self.history = self.center = None\n"),
 ("        root, kept, cvs, differ = Path(self.inputs['npz_root']), [], [], 0\n", "        root, kept, centers, cvs, differ = Path(self.inputs['npz_root']), [], [], [], 0\n"),
 ("                    h, seen, cand = z['s0_obj_trajs'], z['s0_obj_trajs_mask'], z['cand_obj_trajs_mask']\n",
  "                    h, seen, cand, center = z['s0_obj_trajs'], z['s0_obj_trajs_mask'], z['cand_obj_trajs_mask'], z['w_center_objects_world']\n"),
 ("                need(seen[0, 20], 'history_ego_not_current')\n",
  "                need((center.dtype, center.shape) == (np.float32, (10,)) and np.isfinite(center).all(), 'history_shape')\n"
  "                need(seen[0, 20], 'history_ego_not_current')\n"),
 ("            kept.append((h, seen))\n", "            kept.append((h, seen))\n            centers.append(center)\n"),
 ("        self.history, self.cv, self.cv_rules_differ = kept, cvs, int(differ)\n",
  "        self.history, self.center, self.cv, self.cv_rules_differ = kept, centers, cvs, int(differ)\n"))
change('code/prelabel41.py',
 ("    if not rel.free:\n        labels41.attach(rel, src.files, seed).ready()\n", ""),
 ("    src.histories()\n    src.open(seed)\n",
  "    src.histories()\n    if not rel.free:\n        labels41.attach(rel, src.files, seed, labels41.rows(src)).ready()\n    src.open(seed)\n"),
 ('''def annotation_probe(rule):
    """A window without an annotation: either an empty set stands for it, or the reader must take None."""
    if rule == 'no_label_rows':
        import inspect
        need('m.selected_ids is not None' not in inspect.getsource(main.summarize_one), 'reader_needs_a_set_per_window')
''', '''def annotation_probe():
    """A window without an annotation has no label rows; the reader asks that the source's word and the set in hand agree, and nothing else."""
    import inspect
    need('m.has_annotation is (m.selected_ids is not None)' in inspect.getsource(main.summarize_one), 'reader_needs_a_set_per_window')
'''),
 ("    annotation_probe(doc['science']['annotation_absent'])\n", "    annotation_probe()\n"),
 ("def stand_in(m, raw, absent):\n    \"\"\"(y, selected) of one window, from the forecasts and the names of the objects alone; absent: some windows have no annotation.\"\"\"",
  "def stand_in(m, raw):\n    \"\"\"(y, selected, has an annotation) of one window, from the forecasts and the names of the objects alone; some windows have no annotation.\"\"\""),
 ("    return a + .7 * (b - a), None if absent and sha(m.sid.encode())[0] in '01' else frozenset(k for k in (*m.slots[1:], *m.outs) if k is not None and sha(k.encode())[0] in '02468ace')\n",
  "    has = sha(m.sid.encode())[0] not in '01'\n"
  "    return a + .7 * (b - a), frozenset(k for k in (*m.slots[1:], *m.outs) if k is not None and sha(k.encode())[0] in '02468ace') if has else None, has\n"),
 ("            made.append(stand_in(m, raw, doc['science']['annotation_absent'] == 'no_label_rows'))\n", "            made.append(stand_in(m, raw))\n"))
change('code/common41.py',
 ("def formal(src, seed, pair, y=None, selected=None):\n    \"\"\"F beside O: (m, raw, y, cv, order xy).\"\"\"",
  "def formal(src, seed, pair, y=None, selected=None, annotated=None):\n    \"\"\"F beside O: (m, raw, y, cv, order xy). annotated: per window, whether the source has an annotation; the reader compares it with selected.\"\"\""),
 ("            m.selected_ids = selected[i] if selected else None\n", "            m.selected_ids, m.has_annotation = (selected[i], annotated[i]) if selected else (None, False)\n"),
 ("truth() -> (y, selected), asked at the first window of F.", "truth() -> (y, selected, annotated), asked at the first window of F."))
change('code/fit29/main.py',
 ("        need(m.ego==m.slots[0] and m.selected_ids is not None)\n", "        need(m.ego==m.slots[0])\n        need(m.has_annotation is (m.selected_ids is not None))\n"))
change('code/seed41.py',
 ("        self.source = labels41.attach(r.rel, src.files, self.seed)\n", "        rows = labels41.rows(src)\n        self.source = labels41.attach(r.rel, src.files, self.seed, rows)\n"),
 ("        for i, (sid, valid, t) in enumerate(self.source.scan([dict(scenario_id=f.sid, sdc_id=f.ego, superset_index=src.origin[i]) for i, f in enumerate(src.fixed)])):\n",
  "        for i, (sid, valid, t) in enumerate(self.source.scan(rows)):\n"),
 ("        self.scanned = y\n", "        self.scanned = y\n"
  "        if hasattr(self.source, 'fit'):                  # of the past alone: how far the source's own histories are from those the model was fed\n"
  "            c.say(step='seed', seed=self.seed, state='labels scanned', **dict(self.source.fit, largest=int(np.ceil(1e9 * self.source.fit['largest'])), unit='nm'))\n"),
 ("            absent = frozenset() if self.r.doc['science']['annotation_absent'] == 'empty_set' else None\n", ""),
 ("            self.selected = [frozenset(found[s]['selected']) if s in found else absent for s in ids]\n            self.unannotated = sum(s not in found for s in ids)\n",
  "            self.selected = [frozenset(found[s]['selected']) if s in found else None for s in ids]           # none: no label rows\n"
  "            self.annotated = [s in found for s in ids]\n            self.unannotated = self.annotated.count(False)\n"),
 ("lambda: (self.truth.take(), self.truth.selected), sink,", "lambda: (self.truth.take(), self.truth.selected, self.truth.annotated), sink,"))
change('code/release41.py',
 ("ATTACHED = {}                                    # kind of a real label source -> check(entry, seeds) of its form. None is attached.\n", ""),
 ("CV_RULES = ('last_two_valid', 'latest_consecutive_pair')\nABSENT = ('empty_set', 'no_label_rows')\n",
  "FIXED = dict(cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows')      # by the owner, dispatch CL1341 section 1\n"),
 ("    need(x['cv_rule'] in CV_RULES and x['annotation_absent'] in ABSENT, 'science')\n", "    need(all(x[k] == v for k, v in FIXED.items()), 'science')\n"),
 ("science=dict(tolerance=[OPEN, OPEN], cv_rule=OPEN, annotation_absent=OPEN)", "science=dict(FIXED, tolerance=[OPEN, OPEN])"),
 ("def check(path, expected, *,", '''def converted_entry(x):
    """The form of labels41.Converted's entry, one for the three seeds; its paths, never looked at."""
    keys(x, ('kind', 'converted_root', *FIRST_READ), 'labels')
    for k in FIRST_READ:
        keys(x[k], PAIR, 'pair_keys')
    return [absolute(x['converted_root']), *(absolute(x[k]['path']) for k in FIRST_READ)]


FIRST_READ = dict(                                                       # what the Wayformer first read opened
    bindings='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588', annotations='d093def887f4a9813ce99c6b21e2ce30a4eedaab6ee50360077c9e8baec6065c',
    proto='fd2617b038c98cc35efff070d9aaae746831758e7f92d2d58947ddc05a7ac843')
PLACES = dict(converted_root=LABEL_PLACES[1], annotations=LABEL_PLACES[0], bindings='/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json',
              proto='/home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py')
ENTRY = {'made-up': label_entry, 'womd-converted': converted_entry}      # what a rehearsal may name


def the_first_read(x):
    """A real release: the files of the Wayformer first read at their places, and nothing else."""
    converted_entry(x)
    need(all(x[k]['sha256'] == v for k, v in FIRST_READ.items()) and x['converted_root'] == PLACES['converted_root'] and all(x[k]['path'] == PLACES[k] for k in FIRST_READ), 'labels')


ATTACHED = {'womd-converted': the_first_read}                            # kind of a real label source -> check of its entry


def check(path, expected, *,'''),
 ("        need(free or d['labels']['kind'] == 'made-up', 'labels')\n", "        need(free or d['labels']['kind'] in ENTRY, 'labels')\n"),
 ("for p in used + (closed if free else label_entry(d['labels']))), 'outside_rehearsal')", "for p in used + (closed if free else ENTRY[d['labels']['kind']](d['labels']))), 'outside_rehearsal')"),
 ("        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)\n", "        ATTACHED[d['labels']['kind']](d['labels'])\n"))
change('rehearsal/direct41.py',
 ("        m.selected_ids = set(marks[m.sid]['selected']) if m.sid in marks else set()\n", "        m.selected_ids = set(marks[m.sid]['selected']) if m.sid in marks else None\n        m.has_annotation = m.sid in marks\n"),
 ("    if rule == 'last_two_valid':\n", "    assert rule == 'latest_consecutive_pair'\n    if False:\n"))
change('rehearsal/issue41.py', ("annotation_absent='empty_set'", "annotation_absent='no_label_rows'"))
change('rehearsal/run41.py', ("science=dict(tolerance=['TO_BE_FILLED', 1e-9], cv_rule='last_two_valid', annotation_absent='empty_set'))\n",
 "science=dict(tolerance=['TO_BE_FILLED', 1e-9], cv_rule='latest_consecutive_pair', annotation_absent='no_label_rows'))\n"
 "    case('the other rule for the constant speed', 'science', science=lambda x: dict(x, cv_rule='last_two_valid'))\n"
 "    case('an empty set for a window without an annotation', 'science', science=lambda x: dict(x, annotation_absent='empty_set'))"))
print('done')
