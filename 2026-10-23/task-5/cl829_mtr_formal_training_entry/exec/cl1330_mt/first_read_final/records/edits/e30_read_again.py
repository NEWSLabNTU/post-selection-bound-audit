"""Edit 30, after the ruling of 2026-12-24 ~01:08: how often a label file had to be asked for again goes into the access log and the delivery. Until now seed41 said it once, after
the scenes; what the annotation file cost after that, and what a refused source had cost, was not said anywhere. Now one line stands behind the access record of the seed,
written when the source is through or has refused. Usage: e30_read_again.py <folder with code/, rehearsal/ and watch/>"""
import sys
from pathlib import Path
Q = Path(sys.argv[1])


def change(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


change('code/seed41.py',
("and only then the source is opened, once. The truth\n", "and only then the source is opened, once. How often a file of it had to be asked for again is a second line there (read_again; the last such line counts). The truth\n"),
("""    def take(self):
        if self.y is None:
            if self.scanned is None:
                self.open()
            ids = self.src.ids
            found = self.source.annotations(ids)
            need(set(found) <= set(ids) and all(isinstance(a['selected'], (set, frozenset)) and all(isinstance(x, str) for x in a['selected'])
                                                for a in found.values()), 'annotation_form')      # numbers would match no object, silently
            self.selected = [frozenset(found[s]['selected']) if s in found else None for s in ids]           # none: no label rows
            self.annotated = [s in found for s in ids]
            self.unannotated, self.unresolved = self.annotated.count(False), sum(a['unresolved'] for a in found.values())
            self.y = self.scanned
        return self.y
""", """    def take(self):
        if self.y is None:
            try:
                self.read()
            finally:
                self.counted()
        return self.y

    def read(self):
        if self.scanned is None:
            self.open()
        ids = self.src.ids
        found = self.source.annotations(ids)
        need(set(found) <= set(ids) and all(isinstance(a['selected'], (set, frozenset)) and all(isinstance(x, str) for x in a['selected'])
                                            for a in found.values()), 'annotation_form')      # numbers would match no object, silently
        self.selected = [frozenset(found[s]['selected']) if s in found else None for s in ids]           # none: no label rows
        self.annotated = [s in found for s in ids]
        self.unannotated, self.unresolved = self.annotated.count(False), sum(a['unresolved'] for a in found.values())
        self.y = self.scanned

    def counted(self):
        \"\"\"Behind the access record, also where the source refused. What cannot be written ends nothing.\"\"\"
        if self.opened:
            n = dict(seed=self.seed, state='label files read' if self.y is not None else 'label files not read to the end', read_again=getattr(self.source, 'fit', {}).get('read_again', 0))
            c.say(step='seed', **n)
            try:
                with open(self.r.path('ACCESS', self.seed), 'ab') as f:
                    f.write(wire(dict(at=c.clock(), **n)))
                    f.flush()
                    os.fsync(f.fileno())
            except Exception:
                pass
"""),
("import json\nimport signal\n", "import json\nimport os\nimport signal\n"))
change('watch/look41.py',
("""'' if safe else '   <- WATCH WITHOUT A BREAK until F_product is sealed'))
""", """'' if safe else '   <- WATCH WITHOUT A BREAK until F_product is sealed'))
        lines.append('seed %s: %s; asked for again %s times' % (s, opened[-1].get('state', 'label files still being read'), opened[-1].get('read_again', '-')))
"""))
change('rehearsal/labels_try42.py',
("    def disk(n, word='file_unreadable', kind=Refused, pauses=None):\n        t = truth(folder / ('run_disk_%s_%s_%s' % (n, word, pauses)), src, entry)\n",
 "    told = []\n\n    def disk(n, word='file_unreadable', kind=Refused, pauses=None, end='.pkl'):\n        t = truth(folder / ('run_disk_%s_%s_%s%s' % (n, word, pauses, '' if end == '.pkl' else '_notes')), src, entry)\n"),
("            if path.endswith('.pkl') and scenes[2]['id'] in path and left[0]:\n", "            if left[0] and (path == end or end == '.pkl' and path.endswith(end) and scenes[2]['id'] in path):\n"),
("""        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
""", """        x = [json.loads(b) for b in t.r.path('ACCESS', SEED).read_bytes().splitlines()][1:]
        told.append([(b['state'], b['read_again']) for b in x] == [('label files read' if not isinstance(got, str) else 'label files not read to the end', t.source.fit['read_again'])])
        return got if isinstance(got, str) else all(np.array_equal(a, b) for a, b in zip(got, y)), t.source.fit['read_again'], left[0]
"""),
("""        say(got == want, 'a scene file: ' + name, got)
""", """        say(got == want, 'a scene file: ' + name, got)
    got = disk(2, end=entry['annotations']['path'])
    say(got == (True, 2, 0), 'the annotation file, behind all scenes: unreadable twice', got)
    say(told == [True] * 6, 'how often is one line behind each access record, also of a refused source', told)
"""))
change('rehearsal/run41.py',
("""    handed = [J(root / 'admin' / ('HANDED_%s.json' % s)) for s in SEEDS]
    check('acceptance of the records',""", """    handed = [J(root / 'admin' / ('HANDED_%s.json' % s)) for s in SEEDS]
    check('behind each access record: how often a label file was asked for again', [[json.loads(b).get('read_again') for b in (root / 'admin' / ('ACCESS_%s.jsonl' % s)).read_bytes().splitlines()] for s in SEEDS], [[None, 0]] * 3)
    check('acceptance of the records',"""))
