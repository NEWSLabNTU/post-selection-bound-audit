"""e36: the tests of e35 in labels_try42.py and test_watch41.py. Usage: e36_test_every_ask.py <folder with rehearsal/ and watch/>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
p = R / 'rehearsal/labels_try42.py'
t = p.read_text('utf-8')
for a, b in (("        told.append([(b['state'], b['read_again']) for b in x] == [('label files read' if not isinstance(got, str) else 'label files not read to the end', t.source.fit['read_again'])])\n",
              "        n = t.source.fit['read_again']\n        told.append([(b['state'], b['read_again']) for b in x] == [('a label file is asked for again', k + 1) for k in range(n)] + [('label files read' if not isinstance(got, str) else 'label files not read to the end', n)])\n"),
             ("    say(told == [True] * 6, 'how often is one line behind each access record, also of a refused source', told)\n", '''    say(told == [True] * 6, 'each asking again is one line behind the access record, then one for the end, also of a refused source', told)

    # what the file system saw is what is noted: also of the annotation file, asked for once more by a stage ordered again
    def orders(name, takes, bad=0, word='file_unreadable', parse=0, torn=False, dies=0):
        t = truth(folder / ('run_orders_' + name), src, entry)
        L.Converted.PAUSE_S, left, get, seen, framed = 0., [bad, parse], src.files.get, [], L.framed
        note, path = entry['annotations']['path'], t.r.path('ACCESS', SEED)

        class Gone(BaseException):
            pass

        def broken(p, pin):
            if p == note or p.endswith('.pkl'):
                seen.append(p)
                if dies and seen.count(note) == dies:
                    raise Gone
                if p == note and left[0]:
                    left[0] -= 1
                    if torn and left[0] == 1:
                        with open(path, 'ab') as f:
                            f.write(b'{"at":"cut off')
                    raise Refused(word)
            return get(p, pin)

        def lacking(data):
            if left[1]:
                left[1] -= 1
                raise MemoryError('made-up')
            return framed(data)
        src.files.get, L.framed, out = broken, lacking, []
        try:
            for _ in range(takes):
                try:
                    out.append(outcome(t.take))
                except MemoryError:
                    out.append('MemoryError')
                except Gone:
                    out.append('gone')
        finally:
            del src.files.get
            L.Converted.PAUSE_S, L.framed = 3., framed
        rows = look41.rows(path)
        return [x if isinstance(x, str) else all(np.array_equal(a, b) for a, b in zip(x, y)) for x in out], len(seen) - len(set(seen)), rows[-1]['state'], rows[-1]['read_again'], len(rows) - 1
    ends = 'label files read'
    for name, kw, want in (('unreadable ten times, then ordered again', dict(takes=2, bad=10), (['file_unreadable', True], 10, ends, 10, 12)),
                           ('unreadable twenty times, ordered again twice', dict(takes=3, bad=20), (['file_unreadable'] * 2 + [True], 20, ends, 20, 23)),
                           ('another digest once, then ordered again', dict(takes=2, bad=1, word='file_digest'), (['file_digest', True], 1, ends, 1, 3)),
                           ('no memory while it is parsed, then ordered again', dict(takes=2, parse=1), (['MemoryError', True], 1, ends, 1, 3)),
                           ('a note cut off by a full disk', dict(takes=1, bad=2, torn=True), ([True], 2, ends, 2, 3)),
                           ('the process goes at the third asking', dict(takes=1, bad=2, dies=3), (['gone'], 2, 'label files not read to the end', 2, 3))):
        got = orders(name.replace(' ', '_').replace(',', ''), **kw)
        say(got == want, 'the annotation file, asked for and noted: ' + name, got)
''')):
    assert t.count(a) == 1, a[:80]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
