"""On the PC: writes code/cl1162_home from the released generators with the changes of the CL1162 proposal.  Every replacement must match exactly once.
New key "sets" (None = the released place): the folder that holds one seed's sets.  Everything else stays in the P7 folder on /mnt/evo.
Also in make_main_release.py: the exact tmux session name, owed since gate CL1063."""
import hashlib
from pathlib import Path
D = Path(__file__).resolve().parents[1]
C, OUT = D / 'code', D / 'code/cl1162_home'
EDITS = {
    'cl1038/make_main_first.py': [
        ("segment={}, tool={}, gates_code=None)", "segment={}, tool={}, gates_code=None, sets=None)      # sets: CL1162 proposal; None = p7 + '/sets'"),
        ("    landing, place = '%s/s%s' % (s['p6'], ss), '%s/sets/s%s_' % (p7, ss)\n", "    sets = s['sets'] or p7 + '/sets'\n    landing, place = '%s/s%s' % (s['p6'], ss), '%s/s%s_' % (sets, ss)\n"),
        ("output_root=p7 + '/sets', python", "output_root=sets, python"),
        ("dumps(dict(s['tool'], allocator=s['allocator']))", "dumps(dict(s['tool'], allocator=s['allocator'], **({'sets': sets} if s['sets'] else {})))")],
    'cl1038/make_main_release.py': [
        ("session='wfp7_s%s_main', allocator=None)", "session='wfp7_s%s_main', allocator=None, sets=None)"),
        ("GATES = P7 + '/sets/input_gates'\n", "GATES = P7 + '/sets/input_gates'\nSETS = SITE['sets'] or P7 + '/sets'\n"),
        ("place = P7 + '/sets/s%s_' % ss", "place = SETS + '/s%s_' % ss"),
        ("output_root=P7 + '/sets'", "output_root=SETS"),
        ("tmux has-session -t {session} 2>", "tmux has-session -t '={session}' 2>")],
    'cl1058/make_later_release.py': [
        ("session='wfp7_s%s_later', allocator=None)", "session='wfp7_s%s_later', allocator=None, sets=None)"),
        ("GATES = P7 + '/sets/input_gates'\n", "GATES = P7 + '/sets/input_gates'\nSETS = SITE['sets'] or P7 + '/sets'\n"),
        ("place = P7 + '/sets/s%s_' % ss", "place = SETS + '/s%s_' % ss"),
        ("output_root=P7 + '/sets'", "output_root=SETS")],
    'cl1058/make_cl1058.py': [
        ("sys.path.insert(0, str(HERE.parent / 'cl1038'))", "sys.path.insert(0, str(HERE))"),
        ("    pkg, place, tool = '%s/%s_package' % (p7, name), '%s/sets/s%s_' % (p7, ss), ", "    pkg, place, tool = '%s/%s_package' % (p7, name), '%s/s%s_' % (s['sets'] or p7 + '/sets', ss), "),
        ("M.dumps(dict(s['tool'], allocator=s['allocator']))", "M.dumps(dict(s['tool'], allocator=s['allocator'], **({'sets': s['sets']} if s['sets'] else {})))")],
    'cl1038/card_step.py': [], 'cl1058/later_step.py': [], 'cl1058/let_go.py': []}
made = {}
for name, edits in EDITS.items():
    text = (C / name).read_bytes().decode('utf-8')
    for old, new in edits:
        assert text.count(old) == 1, (name, text.count(old), old)
        text = text.replace(old, new)
    made[name.split('/')[1]] = text.encode('utf-8')
OUT.mkdir()
for n, b in made.items():
    with (OUT / n).open('xb') as h:
        h.write(b)
    print(hashlib.sha256(b).hexdigest(), len(b), n)
