from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')


def edit(p, *pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (p.name, t.count(a), a[:70])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')


edit(Q / 'edit23.py',
     ("  \"    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)) or any(", """  \"    if begun:                                            # its process outlives this one: it is waited for, never started beside itself\\n\"
  \"        c.lock(r.admin / ('ALIVE_' + name), 'seed_is_running').close()\\n\"
  \"    need(not begun or any(r.admin.glob('STATE_%s_*.json' % name)) or any("""),
     ("          what is missing, C too, is left to a person\n", "          what is missing, C too, is left to a person. 'seed_is_running': its process is still at work, nothing is lost; wait for its\n          hand-over and give the line again\n"),
     ("labels is not changed. Usage: edit23.py <folder with code/>\"\"\"", "labels is not changed. A seed still at work without its parent is now called that\nand no longer attempt_consumed. Usage: edit23.py <folder with code/ and rehearsal/>\"\"\""))
t = (Q / 'edit23.py').read_text('utf-8')
t += """change('../rehearsal/run41.py',
 ("(10, 'attempt_consumed', 1))\\n    ", "(10, 'attempt_consumed', 1))\\n    ") if False else
 ("check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'attempt_consumed', 1))",
  "check('parent dead, seed computing: not started again', (rc, said[-1]['category'], len(list(admin.glob('START_20261006*')))), (10, 'seed_is_running', 1))"))
"""
t = t.replace(""" ("(10, 'attempt_consumed', 1))\\n    ", "(10, 'attempt_consumed', 1))\\n    ") if False else\n""", '')
(Q / 'edit23.py').write_text(t, 'utf-8', newline='\n')
# the joint verdict of a run without any fault on this set is 2 (records/final/run41_plain.txt line 68), not 0
edit(Q / 'state23.py', ("False, 3 if case == 'all_there' else 0, [],", "False, 3 if case == 'all_there' else 2, [],"), ("chain(0, 0, True, 0, [], None,", "chain(0, 0, True, 2, [], None,"),
     ("Usage: state23.py", "The joint verdict of a run without a fault on this set is 2: all accepted, some values held back.\nUsage: state23.py"))
