"""Edit 25, after the second review (review27, part 'rest'), on a folder with code/ and watch/ given as the only argument.
labels41  a passing want of memory behind the reading of the bytes (unpickling, stacking) is as passing as one in the reading: the whole window is done again within
          the same limits; a window with a future frame that is not valid is counted among the refused ones like every other refusal.
look41    a HOLD counts while the last start of its seed can still read an order (starts and questions are numbered apart); a disk with less than 1 GB is an event even
          when F_product is sealed, for then a HOLD may not be written; a folder that is no run fails; a torn line of a journal is passed over; the receipt of a
          label-free pass or of the joint step stands for a missing EXIT; exit 5 is looked at twice, for the parent writes EXIT a moment after the end."""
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


change('code/labels41.py',
('''    def read(self, x):
        """A passing fault of the disk or of the memory must not end the only read. Nothing of the file was given to anybody yet. A wrong
        digest or a file that changes is refused at once."""
        for k in range(1, self.TRIES + 1):
            try:
                return self.files.get(x['path'], x['sha256'])
            except''', '''    def again(self, do, *x):
        """A passing fault of the disk or of the memory must not end the only read. Nothing of the window or file was given to anybody yet. A wrong
        digest or a file that changes is refused at once."""
        for k in range(1, self.TRIES + 1):
            try:
                return do(*x)
            except'''),
("                    valid, y = self.window(r)\n", "                    valid, y = self.again(self.window, r)\n"),
("Scene(BytesIO(self.read(x))).load()", "Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load()"),
("framed(self.read(a)):", "framed(self.again(self.files.get, a['path'], a['sha256'])):"),
('''        off = float(np.abs(past.astype(float) - fed)[seen[:n]].max())
''', '''        off = float(np.abs(past.astype(float) - fed)[seen[:n]].max())
        future = centred(full[:, 21:].astype(np.float32), c)[j, :30]         # cast first, as there
'''),
('''        need(off <= NEAR, 'label_frame')
        future = centred(full[:, 21:].astype(np.float32), c)[j, :30]         # cast first, as there
''', '''        need(off <= NEAR, 'label_frame')
'''),
('''        return future[:, 9] != 0, future[:, 0:2].astype(np.float64)
''', '''        need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')
        return future[:, 9] != 0, future[:, 0:2].astype(np.float64)
'''))
change('watch/look41.py',
('''     8   the label is open, F_product is not sealed and the disk of the run is nearly full
''', '''     8   a seed is open and the disk of the run is nearly full: less than 5 GB before F_product is sealed, less than 1 GB after it (a question can
         then be asked without its HOLD on the disk)
'''),
('''    return [json.loads(x) for x in p.read_bytes().split(b'\\n')[:-1] if x] if p.exists() else []
''', '''    out = []
    for x in p.read_bytes().split(b'\\n')[:-1] if p.exists() else ():
        try:
            out.append(json.loads(x))
        except ValueError:                               # torn by a full disk; the program passes over it as well
            pass
    return out


def waiting(a, s, alive):
    """Can an order to a question of this seed still be read: its last start has no EXIT, is no closing, and its process is there."""
    p = max(a.glob('START_%s_*.json' % s), key=lambda p: int(p.stem[-2:]))
    argv = tuple(read(p)[0]['argv'])
    return not (a / p.name.replace('START', 'EXIT')).exists() and argv[-1] != 'close' and (alive is None or argv in alive)


def over(a, start):
    """Without an EXIT: has the step left what it leaves only at its end."""
    step = start.stem[6:-3]
    if step == 'joint':
        return any(p.stat().st_mtime >= start.stat().st_mtime for p in a.glob('JOINT_step_*.json'))
    return (a / ('%s.json' % step.replace('prelabel', 'PRELABEL') if step.startswith('prelabel') else 'HANDED_%s.json' % step)).exists()
'''),
('''    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
''', '''    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
    read(a / 'RELEASE.json')                             # not the folder of a run: this look fails, it does not say that all is well
'''),
("not out.exists() and not (a / ('HANDED_%s.json' % name[:-3])).exists())", "not out.exists() and not over(a, p))"),
("[8] * (not safe and free < 5 and not", "[8] * ((free < 1 or not safe and free < 5) and not"),
("not answered(root, p, h, pin) and not (a / ('EXIT_%s' % p.name[5:])).exists() and not", "not answered(root, p, h, pin) and waiting(a, h['seed'], alive) and not"),
('''    while not code and time.time() - t0 < float(stay):
''', '''    if code == 5:                                        # the parent may be about to write EXIT
        time.sleep(PARENT_S)
        lines, code, reached = look(root)
    while not code and time.time() - t0 < float(stay):
'''),
('''        lines, code, now = look(root)
        if now != reached:
''', '''        lines, code, now = look(root)
        if code == 5:
            time.sleep(PARENT_S)
            lines, code, now = look(root)
        if now != reached:
'''),
("SEEDS = ('20261006', '20261007', '20261008')\n", "SEEDS = ('20261006', '20261007', '20261008')\nPARENT_S = 15\n"))
change('watch/look41.py',
("h.get('open', 'not said'))]\n", "h.get('open', 'not said'))] + ['  %s: %s' % (k, h[k]) for k in ('differs', 'counts') if h.get(k)]\n"))
