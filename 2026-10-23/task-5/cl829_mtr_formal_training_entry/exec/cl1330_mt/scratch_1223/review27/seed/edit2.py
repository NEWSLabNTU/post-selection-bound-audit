from pathlib import Path
M = Path(__file__).resolve().parent
p = M / 'fixed/code/seed41.py'
t = p.read_text('utf-8')
for a, b in [
 ("        self.differs = [a for a in ARMS if a in {*self.differs, *arms}]\n",
  "        named = {*self.differs, *arms}\n        self.differs = [a for a in ARMS if a in named]\n"),
 ("""        self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
        self.note(out)
        if self.differs:                                 # what the stage before had sealed when it broke off is not what this one says
            x = self.wait('F_differs', ('accept', 'end'), fault=dict(kind='none', category='F_differs', where=[]), differs=self.differs)
            if x['action'] == 'end':
                return 20
            judged = sha(wire(x))
        tries = 0
""", """        for k in range(3):
            try:
                self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
                break
            except Exception:
                time.sleep(1)
        self.note(out)
        tries, ask = 0, bool(self.differs)
"""),
 ("            if out.failure and not without_C:            # in a live stage only C sets it\n",
  """            if ask:                                      # what the stage before had sealed when it broke off is not what this one says
                x = self.wait('F_differs', ('accept', 'end'), fault=dict(kind='none', category='F_differs', where=[]), differs=self.differs)
                if x['action'] == 'end':
                    return 20
                judged, ask = sha(wire(x)), False
            if out.failure and not without_C:            # in a live stage only C sets it
"""),
 ("                    out, tries, let = new, 0, set()\n", "                    out, tries = new, 0\n")]:
    assert t.count(a) == 1, a[:80]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
q = (M / 'try.py').read_text()
q = q.replace("W = M / 'w'\n", "W = M.parent / 'w'\n").replace("def release(name, faults, mine, **more):\n", "def release(name, faults, mine, **more):\n    name = name + '_fixed'\n")
(M / 'fixed/try.py').write_text(q)
