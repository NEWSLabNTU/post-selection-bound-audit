"""My trial of the remedy, on my own copy only."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'pkg_theirs/code/seed41.py'
t = p.read_text('utf-8')
def change(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
change("""        out, judged = None, 'none'
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
""", """        out, judged, broken = None, 'none', []
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
                broken += self.folders
""")
change("""        self.note(out)
        tries = 0
""", """        self.differs = sorted({a for f in broken for a in unlike(sealed([f]), sealed(self.folders))})
        self.note(out)
        if self.differs:                                 # what a stage sealed before it broke off is not what the next one says
            x = self.wait('F_differs', ('accept', 'end'), differs=self.differs)
            if x['action'] == 'end':
                return 20
            judged = sha(wire(x))
        tries = 0
""")
change("""    differs = sorted({a for f, s in found if f[0] != folders[0] for a in unlike(seen, s)})
""", """    differs = sorted({a for where in stages if where != folders[0] for a in unlike(seen, sealed([where] + [f for f in later if number_of_stage(f) == number(where)]))})
""")
p.write_text(t, 'utf-8', newline='\n')
