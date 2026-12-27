from pathlib import Path
p = Path('../../first_read_two_kept/records/make_watch52.py'); t = p.read_text('utf-8')
R = [("t = p.read_bytes().decode('utf-8')\n", """t = p.read_bytes().decode('utf-8')
c = "['seed 20261006: F_decision is absent', 'seed 20261006: F_pick is NOT TO BE USED']"
if t.count(c) != 1:
    sys.exit('not once')
t = t.replace(c, "['seed 20261006: F_decision is absent, but it was sealed: look for it in the folder of an earlier stage', 'seed 20261006: F_pick is NOT TO BE USED']")      # the run did seal it, only the text of CHECK is made up
"""),
     ("      (['seed 20261006: F_gain was damaged or is gone since it was sealed'], ['20261007', '20261008']))",
      "      (['seed 20261006: F_gain is NOT TO BE USED', 'seed 20261006: F_gain was damaged or is gone since it was sealed'], ['20261007', '20261008']))      # the byte changed is the sign and exponent of the last gain")]
for a, b in R:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
m = Path('mutants_r2.py').read_text('utf-8')
R = [("Supersedes mutants.py (kept). Usage: mutants_r2.py", "Supersedes mutants_r2.py (kept). Usage: mutants_r3.py"),
     ("rehearsal/kept_try51.py", "rehearsal/kept_try52.py"),
     (""" if (weighs(x[a]) if a == 'differs' and a in x else x.get(a))}", " if x.get(a)}"),""", """ if weighs(x.get(a) or ())}", " if x.get(a)}", 'beside_gone'),"""),
     (""" if state == 'F_differs' or self.differs else {}))", " if state == 'F_differs' else {}))"),""", """ if state == 'F_differs' or self.differs else {}))", " if state == 'F_differs' else {}))", 'beside_again'),
    ('always said to be the F sealed first', S, " if number_of_stage(Path(first[0])) == 1 else 'given again')", " if True else 'given again')", 'beside_again'),
    ('F_decision decides nothing, as in the rounds before', S, "BOTH = ('F_gain', 'F_pick') ", "BOTH = ('F_gain', 'F_pick', 'F_decision') ", 'beside_gone'),"""),
     (""""    return {*arms} - {*staged.LOOSE}\\n", "    return {*arms}\\n"),""", """"    return {a for a in arms if re.sub(r'_\\\\d+$', '', a) not in BOTH}\\n", "    return {*arms}\\n", 'beside_dies'),"""),
     ("    name, file, a, b = CASES[i]\n", "    name, file, a, b, *case = CASES[i]\n"),
     ("str(B), 'beside_dies']", "str(B), *case]")]
for a, b in R:
    assert m.count(a) == 1, (m.count(a), a)
    m = m.replace(a, b)
Path('../../first_read_two_kept/records/mutants_r3.py').write_text(m, 'utf-8', newline='\n')
