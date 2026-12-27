from pathlib import Path
p = Path(__file__).resolve().parent / 'pkg_mine/code/seed41.py'
t = p.read_text('utf-8')
def change(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
# 1: stages that broke off are compared
change("""        out, judged = None, 'none'
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
""", """        out, judged, broken, asked, let = None, 'none', [], False, set()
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
        if self.differs:
            x = self.wait('F_differs', ('accept', 'end'), differs=self.differs)
            if x['action'] == 'end':
                return 20
            judged = sha(wire(x))
        tries = 0
""")
change("""            if out.failure and judged == 'none':         # in a live stage only C sets it
""", """            if out.failure and not asked:                # in a live stage only C sets it
""")
change("""                    out, tries = new, 0
""", """                    out, tries, let = new, 0, set()
""")
change("""                judged = sha(wire(x))
            self.note(out)
            try:
""", """                judged, asked = sha(wire(x)), True
            self.note(out)
            try:
""")
# 4: what a person let through stays let through
change("""            while staged.unfinished(out):
                last = 'none'
""", """            while set(staged.unfinished(out)) - let:
                last = 'none'
""")
change("""                    if x['action'] == 'accept':
                        break
            if out.failure""", """                    if x['action'] == 'accept':
                        let = set(staged.unfinished(out))
                        break
            if out.failure""")
# 3 and the union of 1 in no_C
change("""        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(kind=out.failure, category='C', where=[])
""", """        first, state, words, why, before = self.folders, 'C_failed', ('stage', 'accept'), dict(kind=out.failure, category='C', where=[]), self.differs
""")
change("""                    new = self.stage()
                finally:                                 # also what it sealed before it broke off
                    self.differs = unlike(sealed(first), sealed(self.folders))
""", """                    new = self.stage()
                    for k in range(BY_ITSELF):           # an analysis of F that broke off once, as in a first stage
                        if not new.failure and any(a[0] == 'F' for a in staged.unfinished(new)):
                            try:
                                self.finish(new, spare=bool(self.r.spare) and k % 2 == 1)
                            except BaseException:
                                pass                     # what is missing is named below
                finally:                                 # also what it sealed before it broke off
                    now = unlike(sealed(first), sealed(self.folders))
                    self.differs = sorted({*before, *now})
""")
change("""category='C' if new.failure else 'F_differs' if self.differs else 'F_not_whole', where=[])
""", """category='C' if new.failure else 'F_differs' if now else 'F_not_whole', where=[],
                           missing=sorted(set(said(sealed(first))) - set(said(sealed(self.folders)))), tried=[Path(f).name for f in self.folders])
""")
change("""            if self.differs:
                state, words""", """            if now:
                state, words""")
# 2
change("""    differs = sorted({a for f, s in found if f[0] != folders[0] for a in unlike(seen, s)})
""", """    differs = sorted({a for f in stages if f != folders[0] for a in unlike(seen, sealed([f] + [g for g in later if number_of_stage(g) == number(f)]))})
""")
p.write_text(t, 'utf-8', newline='\n')
