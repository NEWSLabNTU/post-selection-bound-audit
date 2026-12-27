from pathlib import Path
Q = Path(__file__).resolve().parent / 'repaired/code'


def change(name, *pairs):
    t = (Q / name).read_bytes().decode()
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    (Q / name).write_bytes(t.encode())


change('parent41.py', ("r.path('STATE', int(name)).exists()", "any(r.admin.glob('STATE_%s_*.json' % name))"))
change('seed41.py',
       ("self.holds, self.folders = c.Run(rel), seed, time.time(), 0, []", "self.holds, self.notes, self.folders = c.Run(rel), seed, time.time(), 0, 0, []"),
       ("    def wait(self, state, allowed, **more):\n", '''    def note(self, out):
        """A new file each time; 'close' works from the last one."""
        self.notes += 1
        try:
            put(self.r.path('STATE', self.seed, self.notes), wire(self.state(out)))
        except OSError:                                  # no room: the process still has it all
            pass

    def wait(self, state, allowed, **more):
'''),
       ("                    x = self.wait('records_open', ('finish', 'accept', 'end'),", '''                    self.note(out)
                    x = self.wait('records_open', ('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end'),'''),
       ('''            try:
                put(self.r.path('STATE', self.seed), wire(self.state(out)))
            except OSError:                              # there already, or no room: the process still has it all
                pass
''', "            self.note(out)\n"),
       ("    x = read_json(r.path('STATE', seed))\n", '''    x = None
    for p in sorted(r.admin.glob('STATE_%d_*.json' % seed)):
        try:
            x = read_json(p)
        except Refused:                                  # the process died while it wrote this one
            pass
    need(x, 'nothing_to_close')
'''),
       ("    need(rc in (0, 3), 'acceptance_refused')\n", '''    judged, order = 'none', r.orders / ('ORDER_%d_close.json' % seed)
    if rc == 1 and staged.kept(x['handed']['receipts'], 'F_product') and order.exists():
        o = json.loads(order.read_bytes())
        need(o['seed'] == seed and o['hold'] == sha(wire(x)) and o['action'] == 'accept' and o['by'], 'order')
        judged = sha(wire(o))
    if rc not in (0, 3) and judged == 'none':
        c.say(step='seed', seed=seed, state='refused by the acceptance', rc=rc, hold=sha(wire(x)), order=order.name)
        raise Refused('acceptance_refused')
'''),
       ("dict(x, acceptance=rc, judged='none',", "dict(x, acceptance=rc, judged=judged,"))
