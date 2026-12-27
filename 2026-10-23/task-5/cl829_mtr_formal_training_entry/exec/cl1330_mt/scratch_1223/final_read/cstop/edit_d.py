"""One rule, in the live process and after its death, for when a stage given again may stand for the first. On top of edit_c.py: the same lines
stand in my copy (9c318599) and in first_read_final (a290d51d). Usage: edit_d.py <seed41.py> <new file> [<hooks26.py> <state26.py>, changed in place]"""
import hashlib
import sys
from pathlib import Path

CODE = [
    ('''                whole = {a for a in staged.unfinished(new) if a[0] == 'F'} <= set(staged.unfinished(out))
                if whole and not new.failure and not self.differs:
                    return new, None
''', '''                whole = gives_back(sealed(first), sealed(self.folders))
                if whole and not new.failure:
                    return new, None
'''),
    ("category='C' if new.failure else 'F_differs' if whole else 'F_not_whole', where=[])", "category='C' if new.failure else 'F_differs' if self.differs else 'F_not_whole', where=[])"),
    ('''def unlike(one, two):
    """The records of F that both stages sealed and that do not say the same. An analysis stored as failed says nothing yet."""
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
''', '''def said(seen):
    """{record of F: its digest without the name it was written under}, None if it cannot be read. An analysis stored as failed says nothing yet."""
    out = {}
    for arm in (a for a in ARMS if a[0] == 'F' and staged.kept(seen, a)):
        line, _, bare = seen[staged.kept(seen, arm)]
        try:
            if arm not in staged.WHERE or staged.settled(json.loads(line)['document']):
                out[arm] = bare
        except (ValueError, KeyError, TypeError):
            out[arm] = None
    return out


def unlike(one, two):
    """The records of F that both stages sealed and that do not say the same."""
    one, two = said(one), said(two)
    return [a for a in one if a in two and (one[a] is None or one[a] != two[a])]


def gives_back(one, two):
    """May the stage given again stand for the first? All that one has of F is there and says the same. F_decision is waited for nowhere."""
    return not unlike(one, two) and set(said(one)) - {'F_decision'} <= set(said(two))
'''),
    ("and staged.kept(s, 'C_product') and not staged.kept(seen, 'C_product') and not unlike(seen, s):", "and staged.kept(s, 'C_product') and not staged.kept(seen, 'C_product') and gives_back(seen, s):"),
]
HOOKS = [
    ("""  die_at_state:n      gone when the n-th STATE would be written\"""", """  die_at_state:n      gone when the n-th STATE would be written
  late                in the second stage F_profile cannot be written, under neither of its names\""""),
    ("""    if 'die_at_state' in mine:
""", """    if 'late' in mine:
        import store41
        begin, stages = store41.Sink.begin_exclusive, []

        def begin_exclusive(self, seed, arm):
            stages.extend([1] * (arm == 'F'))
            if len(stages) == 2 and arm.startswith('F_profile'):
                raise OSError('made-up')
            return begin(self, seed, arm)
        store41.Sink.begin_exclusive = begin_exclusive
    if 'die_at_state' in mine:
"""),
]
STATE = [
    ("""  no_state    as differs,""", """  not_whole   given again, C is there but a record of F is not, gone while it waits: the first stage counts, C named
  no_state    as differs,"""),
    ("""    differs=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1), no_state""", """    not_whole=(['write:C:1'], ['late', 'die_waiting:2'], ['stage'], 2, 1),
    differs=(['write:C:1', 'moved_table'], ['die_waiting:2'], ['stage'], 2, 1), no_state"""),
    ("""(code, len(list(admin.glob('HOLD_*'))), len(states()), handed.exists()), (9, held, noted, False))
""", """(code, len(list(admin.glob('HOLD_*'))), len(states()), handed.exists()), (9, held, noted, False))
if held == 2:
    check('why it waits the second time', [J(sorted(admin.glob('HOLD_*'))[-1])[k] for k in ('state', 'differs')] + [J(sorted(admin.glob('HOLD_*'))[-1])['fault']['category']],
          ['C_failed', [], 'F_not_whole'] if case == 'not_whole' else ['F_differs', ['F_statistics'], 'F_differs'])
"""),
]


def change(src, dst, pieces):
    text = Path(src).read_bytes().decode('utf-8')
    for a, b in pieces:
        assert text.count(a) == 1, (src, text.count(a), a)
        text = text.replace(a, b)
    Path(dst).write_bytes(text.encode('utf-8'))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), len(text.splitlines()), dst)


change(sys.argv[1], sys.argv[2], CODE)
if sys.argv[3:]:
    change(sys.argv[3], sys.argv[3], HOOKS)
    change(sys.argv[4], sys.argv[4], STATE)
