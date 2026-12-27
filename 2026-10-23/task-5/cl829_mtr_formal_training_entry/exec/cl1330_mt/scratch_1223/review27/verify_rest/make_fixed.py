from pathlib import Path
V = Path(__file__).resolve().parent / 'fixed'
def edit(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit(V / 'watch/look41.py', [
 ("""    return [json.loads(x) for x in p.read_bytes().split(b'\\n')[:-1] if x] if p.exists() else []
""", """    out = []
    for x in p.read_bytes().split(b'\\n')[:-1] if p.exists() else ():
        try:
            out.append(json.loads(x))
        except ValueError:
            pass
    return out
"""),
 ("""    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
""", """    a, lines, codes, reached, alive = root / 'admin', [], [], [], processes()
    read(a / 'RELEASE.json')
"""),
 ("""            codes += [5] * (there is False and not out.exists() and not (a / ('HANDED_%s.json' % name[:-3])).exists())
""", """            over = 'PRELABEL_' + name[9:-3] if name.startswith('prelabel_') else 'HANDED_' + name[:-3]
            codes += [5] * (there is False and not out.exists() and not (a / (over + '.json')).exists())
"""),
 ("""        codes += [8] * (not safe and free < 5 and not (a / ('HANDED_%s.json' % s)).exists())
""", """        codes += [8] * (free < (1 if safe else 5) and not (a / ('HANDED_%s.json' % s)).exists())
"""),
 ("""        if not answered(root, p, h, pin) and not (a / ('EXIT_%s' % p.name[5:])).exists() and not (a / ('HANDED_%s.json' % h['seed'])).exists():
""", """        last = max(a.glob('START_%s_*.json' % h['seed']), key=lambda q: int(q.stem[-2:]))
        argv = read(last)[0]['argv']
        waits = not (a / last.name.replace('START', 'EXIT')).exists() and argv[-1] != 'close' and (alive is None or tuple(argv) in alive)
        if waits and not answered(root, p, h, pin) and not (a / ('HANDED_%s.json' % h['seed'])).exists():
"""),
])
edit(V / 'code/labels41.py', [
 ("""            try:
                with closed('label_scene'):
                    valid, y = self.window(r)
""", """            try:
                with closed('label_scene'):
                    valid, y = self.whole(r)
                    need(valid.all() and np.isfinite(y).all(), 'label_window')
"""),
 ("""    def window(self, r):
""", """    def whole(self, r):
        for k in range(1, self.TRIES + 1):
            try:
                return self.window(r)
            except MemoryError:
                if k == self.TRIES or not self.pauses:
                    raise
            self.pauses -= 1
            self.fit['read_again'] += 1
            time.sleep(self.PAUSE_S)

    def window(self, r):
"""),
])
