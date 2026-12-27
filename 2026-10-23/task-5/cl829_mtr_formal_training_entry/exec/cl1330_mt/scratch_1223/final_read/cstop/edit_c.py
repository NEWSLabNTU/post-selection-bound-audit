"""Changes seed41.py so that a C that broke off stops and waits for a person. Each piece must be there exactly once.
Usage: edit_c.py <seed41.py, delivered 9649eb5c> <new file>"""
import hashlib
import sys
from pathlib import Path

PIECES = [
    # ---------------------------------------------------------------- the text at the top
    ("this stays in no list", None),
    ("""  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed
  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it; not offered while F_product is
          open, for without it there is no joint step. Where the acceptance refused: the seed is handed over as it is, marked as
          judged; not offered where the acceptance gave no verdict
  end     end the process; what is open stays named and is lost with it
""", """  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed, or C did
  accept  a person has judged. Where a record stays open for good: the acceptance runs and names it; not offered while F_product is
          open, for without it there is no joint step. Where the acceptance refused: the seed is handed over as it is, marked as
          judged; not offered where the acceptance gave no verdict. Where C broke off: the seed goes on without C, marked as judged
  end     end the process; what is open stays named and is lost with it
C broke off while it was read or sealed: first F is completed, then the process waits (C_failed: stage, accept). What F has sealed is not
touched. A stage given again takes the truth from memory and is handed over instead of the first one only if it has C and each record of F
says byte for byte what the first one says, the name it was written under apart. If one does not: F_differs, accept (the first F, without C)
or end. Until a person has let it go C is named as open, in STATE too, so a seed that died while it waited is not closed without a person.
"""),
    # ---------------------------------------------------------------- the live process
    ("from store41 import Refused, Sink, digest,", "from store41 import ARMS, Refused, Sink, digest,"),
    ("""class Seed:
    def __init__(self, rel, seed):
""", """class Seed:
    differs = []                                         # records of F that a stage given again for C did not give back as they were sealed

    def __init__(self, rel, seed):
"""),
    ("""        new = fresh(base, '%s_%02d' % (kind, k))
""", """        n = 1 if kind == 'stage' else number_of_stage(self.folders[0])
        new = fresh(base, '%s_%02d%s' % (kind, k, '' if n == 1 else '_of_%02d' % n))       # last_state() must know which stage it completes
"""),
    ("""                    open=staged.unfinished(out))

""", """                    open=staged.unfinished(out) + ['C'] * bool(out.failure), differs=self.differs)

"""),
    ("""    def run(self):
        out, judged = None, 'none'
""", """    def no_C(self, out):
        \"\"\"C broke off. Asks until a person lets the seed go without it, or a stage given again has C and the same F: (its state, None) or
        (None, the order). In every other case the first stage stays the one that counts.\"\"\"
        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(kind=out.failure, category='C', where=[])
        while True:
            x = self.wait(state, words, fault=why, differs=self.differs)
            if x['action'] != 'stage':
                return None, x
            try:
                try:
                    new = self.stage()
                finally:                                 # also what it sealed before it broke off
                    self.differs = unlike(sealed(first), sealed(self.folders))
                whole = {a for a in staged.unfinished(new) if a[0] == 'F'} <= set(staged.unfinished(out))
                if whole and not new.failure and not self.differs:
                    return new, None
                why = dict(kind=new.failure or 'none', category='C' if new.failure else 'F_differs' if whole else 'F_not_whole', where=[])
            except BaseException as e:
                why = c.fault(e)
            if self.differs:
                state, words = 'F_differs', ('accept', 'end')
            self.folders, new = first, None

    def run(self):
        out, judged = None, 'none'
"""),
    ("""                    if x['action'] == 'accept':
                        break
            self.note(out)
            try:
""", """                    if x['action'] == 'accept':
                        break
            if out.failure and judged == 'none':         # in a live stage only C sets it
                new, x = self.no_C(out)
                if new:
                    out, tries = new, 0
                    c.say(step='seed', seed=self.seed, state='stage over, F as before', open=staged.unfinished(out), C='sealed')
                    self.note(out)
                    continue
                if x['action'] == 'end':
                    return 20
                judged = sha(wire(x))
            self.note(out)
            try:
"""),
    # ---------------------------------------------------------------- what lies on the disk
    ("""def number_of(state):
    return int(state.stem.split('_')[2])
""", """def number_of(state):
    return int(state.stem.split('_')[2])


def number_of_stage(folder):
    \"\"\"Of stage_02, or of finish_01_of_02, which completes it; finish_01 completes the first.\"\"\"
    kind, k, *more = Path(folder).name.split('_')
    return int(k) if kind == 'stage' else int(more[-1]) if more else 1
"""),
    ("""def first_line(p):
    \"\"\"(header line, digest) of one sealed record, read in pieces of 1 MB. (None, None) if it cannot be read.\"\"\"
    try:
        with opened(p) as f:
            line = f.readline()
            d = sha256(line)
            for b in iter(lambda: f.read(1 << 20), b''):
                d.update(b)
        return line, d.hexdigest()
    except (OSError, Refused):
        return None, None
""", """def first_line(p):
    \"\"\"(header line, digest, digest without the name it was written under) of one sealed record, read in pieces of 1 MB. Three times None if it
    cannot be read.\"\"\"
    try:
        with opened(p) as f:
            line = bare = f.readline()
            try:
                bare = wire(dict(json.loads(line), arm='any'))
            except (ValueError, TypeError):
                pass
            d, e = sha256(line), sha256(bare)
            for b in iter(lambda: f.read(1 << 20), b''):
                d.update(b)
                e.update(b)
        return line, d.hexdigest(), e.hexdigest()
    except (OSError, Refused):
        return None, None, None


def sealed(folders):
    return {p.name: first_line(p) for f in folders for p in Path(f).iterdir() if named(p.name)}


def unlike(one, two):
    \"\"\"The records of F that both stages sealed and that do not say the same. An analysis stored as failed says nothing yet.\"\"\"
    def says(seen, arm):                                 # False: nothing to compare. None: it cannot be read
        a = staged.kept(seen, arm)
        if a is None:
            return False
        line, _, bare = seen[a]
        try:
            return (arm not in staged.WHERE or staged.settled(json.loads(line)['document'])) and bare
        except (ValueError, KeyError, TypeError):
            return None
    pairs = {arm: (says(one, arm), says(two, arm)) for arm in ARMS if arm[0] == 'F'}
    return [arm for arm, x in pairs.items() if False not in x and (None in x or x[0] != x[1])]
"""),
    ("""    'unlogged', a STATE that is damaged or contradicts a file and its line in 'passed_over'. Only F_product has to be whole.\"\"\"
""", """    'unlogged', a STATE that is damaged or contradicts a file and its line in 'passed_over'. Only F_product has to be whole. Of two stages the
    first counts; the one given again for C only if it has the product of C and the same F. Where their F differ, 'differs' names it.\"\"\"
"""),
    ("""    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)          # made only after the last stage had returned
""", """    later = sorted((f for b in homes for f in b.glob('finish_*')), key=number)
"""),
    ("""    for i, where in enumerate(stages):
        folders, at = [where] + (later if i == 0 else []), {}
""", """    for where in stages:
        folders, at = [where] + [f for f in later if number_of_stage(f) == number(where)], {}
"""),
    ("""        for f, s in found[1:]:                           # a stage given again that died early: the one before may hold more of the same
            if len(s) > len(seen) and all(s[staged.kept(s, a)] == seen[staged.kept(seen, a)] for a in ('F', 'F_product') if staged.kept(s, a) and staged.kept(seen, a)):
                folders, seen = f, s
    got, changed""", """        for f, s in found[1:]:                           # a stage given again that died early: the one before may hold more of the same
            if len(s) > len(seen) or unlike(s, seen):
                folders, seen = f, s
    for f, s in found:                                   # given again for C, whole, and gone before its first STATE
        if number(f[0]) > number(folders[0]) and staged.kept(s, 'C_product') and not staged.kept(seen, 'C_product') and not unlike(seen, s):
            x, folders, seen = None, f, s
            break
    differs = sorted({a for f, s in found if f[0] != folders[0] for a in unlike(seen, s)})
    got, changed"""),
    ("""    for arm, (_, h) in seen.items():
""", """    for arm, (_, h, _) in seen.items():
"""),
    ("""and x.get('spare', 'there or not needed') == spare:
        return x""", """and x.get('spare', 'there or not needed') == spare \\
            and sorted(x.get('differs', [])) == differs:
        return x"""),
    ("""                open=still + (['C'] if lost and (not x or 'C' in x['open']) and 'C' not in failed else []), changed=changed, spare=spare,
""", """                open=still + ['C'] * lost, changed=changed, spare=spare, differs=differs,
"""),
    ("""    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over') if x.get(a)}
""", """    asks = {a: x[a] for a in ('open', 'changed', 'unlogged', 'passed_over', 'differs') if x.get(a)}
"""),
]

old = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(old).hexdigest() == '9649eb5cda6806fdbe3a7a9a538e911cccd5c731951f31add7110be609176e8c'
text = old.decode('utf-8')
for a, b in PIECES:
    if b is None:                                        # the counter must be able to say no
        assert text.count(a) == 0, a
        continue
    assert text.count(a) == 1, (text.count(a), a)
    text = text.replace(a, b)
Path(sys.argv[2]).write_bytes(text.encode('utf-8'))
print(hashlib.sha256(text.encode('utf-8')).hexdigest(), len(text.splitlines()), 'lines')
