"""Edit 27, after the second review (review27, part 'seed'), on a folder with code/ given as the only argument. seed41.py:
told_apart  the names were asked of a generator inside the comprehension: it was empty after the first name, so of a stage given again after stage_failed only a different F
            was noticed, never F_statistics or another record. Now they are collected once.
run         the comparison is tried three times; if it cannot be made, that counts as different and a person is asked, the fault says F_not_compared;
            the question about a different F comes behind finish(): while it waits, F_product must lie there sealed, or a death would lose the seed;
            what a person let through stays let through when C makes the stage be given again;
            the question about a different F says in 'counts' which F 'accept' hands over: the two places mean opposite ones."""
import sys
from pathlib import Path
p = Path(sys.argv[1]) / 'code/seed41.py'
t = p.read_text('utf-8')
for a, b in (
('''            x = self.wait(state, words, fault=why, differs=self.differs)
''', '''            x = self.wait(state, words, fault=why, differs=self.differs, **(dict(counts='the F sealed first, without C') if state == 'F_differs' else {}))
'''),
('''or end. Until a person has let it go C''', '''or end. After a fault of the stage itself, stage_failed, the stage given again is the one that counts: if a record of F says something else there
than the broken one had sealed, F_differs comes behind finish(), accept (the F given again) or end. 'counts' in the HOLD names the F that accept
hands over. Until a person has let it go C'''),
('''        self.differs = [a for a in ARMS if a in {*self.differs, *arms}]
''', '''        both = {*self.differs, *arms}                    # once: arms may be a generator
        self.differs = [a for a in ARMS if a in both]
'''),
('''        self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
        self.note(out)
        if self.differs:                                 # what the stage before had sealed when it broke off is not what this one says
            x = self.wait('F_differs', ('accept', 'end'), fault=dict(kind='none', category='F_differs', where=[]), differs=self.differs)
            if x['action'] == 'end':
                return 20
            judged = sha(wire(x))
        tries = 0
''', '''        apart, cause = 'F_not_compared', dict(kind='none', where=[])
        for _ in range(3):                               # what the stage before had sealed when it broke off, against what this one says
            try:
                self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
                apart, cause = 'F_differs' if self.differs else '', dict(kind='none', where=[])
                break
            except Exception as e:                       # a passing fault of the disk is neither agreement nor the end of the seed
                cause = c.fault(e)
                time.sleep(1)
        else:
            self.told_apart(['F'])
        self.note(out)
        tries = 0
'''),
('''                        let = set(staged.unfinished(out))
            if out.failure''', '''                        let = set(staged.unfinished(out))
            if apart:                                    # asked when F_product is sealed: a death while it waits must not lose it
                x = self.wait('F_differs', ('accept', 'end'), fault=dict(cause, category=apart), differs=self.differs, counts='the F given again')
                if x['action'] == 'end':
                    return 20
                judged, apart = sha(wire(x)), ''
            if out.failure'''),
("                    out, tries, let = new, 0, set()\n", "                    out, tries = new, 0                  # what a person let through is not asked again\n")):
    assert t.count(a) == 1, (t.count(a), a[:70])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
