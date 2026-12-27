"""e35: every asking for a label file beyond its first is counted, also the one of a stage ordered again, and is noted beside the access record at once, so that the number outlives the process.
A note cut off by a full disk does not swallow the next. After a refused digest of a label file only the owner may order the stage again. Found by the second review of 2026-12-24.
Usage: e35_every_ask.py <folder with code/, rehearsal/, watch/, INTERFACE_r2.md, WATCH_...md>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])


def ch(name, *pairs):
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:80])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


ch('code/labels41.py',
   ("    windows were refused, by which word, at which line.\"\"\"\n    TRIES", "    windows were refused, by which word, at which line.\n    read_again counts every asking for a label file beyond its first; told() is called at each.\"\"\"\n    TRIES"),
   ("        self.wrong, self.pauses = {}, 60                 # in the whole read, or a dead disk would hold it for days\n",
    "        self.wrong, self.pauses = {}, 60                 # in the whole read, or a dead disk would hold it for days\n        self.asks, self.told = 0, lambda: None\n"),
   ("    def again(self, do, *x):\n", "    def repeated(self):\n        self.fit['read_again'] += 1\n        self.told()\n\n    def again(self, do, *x):\n"),
   ("            self.pauses -= 1\n            self.fit['read_again'] += 1\n", "            self.pauses -= 1\n            self.repeated()\n"),
   ("        a, keep, found, out = self.entry['annotations'], set(ids), {}, {}\n",
    "        a, keep, found, out = self.entry['annotations'], set(ids), {}, {}\n        self.asks += 1\n        if self.asks > 1:                                # by a stage ordered again after the file was refused\n            self.repeated()\n"))
ch('code/seed41.py',
   ("and only then the source is opened, once. How often a file of it had to be asked for again is a second line there (read_again; the last such line counts). The truth\n",
    "and only then the source is opened, once. How often a file of it had to be asked for again is noted behind it (read_again; the last such line counts). The truth\n"),
   ("        self.opened = True\n        y = []\n", "        self.opened = True\n        self.source.told = lambda: self.counted('a label file is asked for again')\n        y = []\n"),
   ('''    def counted(self):
        """Behind the access record, also where the source refused. What cannot be written ends nothing."""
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
''', '''    def counted(self, state=None):
        """Behind the access record: at once whenever a label file is asked for again, so that the number outlives the process, and when they were
        taken, also where the source refused. What cannot be written ends nothing."""
        if self.opened:
            try:
                n = dict(seed=self.seed, state=state or ('label files read' if self.y is not None else 'label files not read to the end'), read_again=getattr(self.source, 'fit', {}).get('read_again', 0))
                c.say(step='seed', **n)
                with open(self.r.path('ACCESS', self.seed), 'rb+') as f:
                    f.seek(-1, os.SEEK_END)
                    torn = f.read(1) != b'\\n'            # the note before it, cut off by a full disk
                    f.seek(0, os.SEEK_END)
                    f.write(b'\\n' * torn + wire(dict(at=c.clock(), **n)))
                    f.flush()
                    os.fsync(f.fileno())
            except Exception:
                pass
'''))
ch('watch/look41.py',
   ("        lines.append('seed %s: %s; asked for again %s times' % (s, opened[-1].get('state', 'label files still being read'), opened[-1].get('read_again', '-')))\n",
    "        lines.append('seed %s: %s; asked for again %s times' % (s, opened[-1].get('state', 'label files not read to the end so far'), opened[-1].get('read_again', 0)))      # each time is noted at once\n"),
   ("            lines += ['  %s: %s' % (w, WHO[w]) for w in h['allowed']]\n",
    "            lines += ['  %s: %s' % (w, 'ONLY THE OWNER, the digest of a label file was refused' if w == 'stage' and refused(h) else WHO[w]) for w in h['allowed']]\n"),
   ("def rows(p):\n", '''def refused(hold):
    """A label file had other bytes than the bindings say, or changed while it was read."""
    f = hold.get('fault') or {}
    return f.get('category') in ('file_digest', 'file_changed') and any(w[0] == 'labels41.py' for w in f.get('where', []))


def rows(p):
'''))
ch('watch/answer41.py',
   ("It refuses: a word the HOLD does not allow; stage or check a second time at the same place of a seed without the owner's words;",
    "It refuses: a word the HOLD does not allow; stage or check a second time at the same place of a seed without the owner's words; stage after the digest of a label file was refused, without them;"),
   ("        need(word in x['allowed'], 'word_not_allowed')\n",
    "        need(word in x['allowed'], 'word_not_allowed')\n        f = x.get('fault') or {}\n        need(who == 'owner' or word != 'stage' or f.get('category') not in ('file_digest', 'file_changed') or all(w[0] != 'labels41.py' for w in f['where']),\n             'the_digest_of_a_label_file_was_refused_ask_the_owner')\n"))
ch('watch/test_watch41.py',
   ("('a disk that failed three times', b[:1] + [json.dumps(dict(json.loads(b[-2]), read_again=3)).encode(), b''], 'label files read; asked for again 3 times'),\n                          ('while they are read', b[:1] + [b''], 'label files still being read; asked for again - times')):\n",
    "('a disk that failed three times', b[:1] + [json.dumps(dict(json.loads(b[-2]), read_again=3)).encode(), b''], 'label files read; asked for again 3 times'),\n                          ('while they are read', b[:1] + [b''], 'label files not read to the end so far; asked for again 0 times'),\n                          ('a process that died behind two repeats', b[:1] + [json.dumps(dict(json.loads(b[-2]), state='a label file is asked for again', read_again=k)).encode() for k in (1, 2)] + [b''],\n                           'a label file is asked for again; asked for again 2 times')):\n"))
ch('INTERFACE_r2.md',
   ("Behind it, in the same file admin/ACCESS_<seed>.jsonl, one more line each time the\n    label files were taken: {at, seed, state: 'label files read' | 'label files not read to the end', read_again: n}. n counts the readings that were repeated because the disk did not give the bytes, over the whole\n    process; a digest that is not the one in the bindings is refused at once and never repeated. The last such line holds; if it cannot be written the read goes on.",
    "Behind it, in the same file admin/ACCESS_<seed>.jsonl, one more line at once\n    whenever a label file is asked for again and one each time the label files were taken: {at, seed, state: 'a label file is asked for again' | 'label files read' | 'label files not read to the end', read_again: n}.\n    n counts every asking for a label file beyond its first, over the whole process: after a passing fault of the disk or the memory, and of the annotation file by a stage ordered again. A digest that is not\n    the one in the bindings is refused at once; the stage is then ordered again by the owner alone (answer41.py). The last such line holds; if it cannot be written the read goes on."))
