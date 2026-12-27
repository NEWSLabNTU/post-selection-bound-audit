import sys
from pathlib import Path
R = Path(sys.argv[1])
EDITS = {'look41.py': [
    ("SAID = ('state', 'category', 'rc', 'open',", "BESIDE = tuple('HELD ' + x + y for x in ('', 'NOT TO BE USED, ') for y in ('F_decision', 'F_gain', 'F_pick'))      # three records that refuse nothing\nSAID = ('state', 'category', 'rc', 'supplement', 'open',"),
    ("With seconds given it comes back", "What the acceptance says about F_decision, F_gain and F_pick is printed for each seed; it is no event and does not keep the next seed from starting, but it is told to the owner.\nWith seconds given it comes back"),
    ("""            lines.append('seed %s: %s says first "%s", last "%s"' % (s, checks[-1].name, said[0], said[-1]))\n""",
     """            lines.append('seed %s: %s says first "%s", last "%s"' % (s, checks[-1].name, said[0], said[-1]))\n            lines += ['seed %s: %s   <- TELL THE OWNER, no reason to stop' % (s, w[5:]) for w in said if w.startswith(BESIDE)]\n""")],
 'test_watch41.py': [
    ("r = cut('review', 'on_the_spare_disk',", """r = cut('beside', 'beside_it', ('START_joint', 'EXIT_joint', 'JOINT'))
x, text = all_of(r, set())
told = [w.split('   <-')[0] for w in text.splitlines() if 'TELL THE OWNER' in w]
check('what the acceptance says of F_gain and F_pick is told, and is no event', (x, told, text.count('the next seed may start')),
      ([], ['seed 20261007: F_gain: absent, it was not kept', 'seed 20261008: F_gain: absent, it was not kept', 'seed 20261008: F_pick: absent, it was not kept'], 3))
check('nothing of the kind where all is there', 'TELL THE OWNER' in all_of(cut('plain', 'nothing_beside'), set(), True)[1], False)

r = cut('review', 'on_the_spare_disk',""")]}
for name, pairs in EDITS.items():
    p = R / name
    t = p.read_bytes().decode('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
    print(name, len(pairs))
