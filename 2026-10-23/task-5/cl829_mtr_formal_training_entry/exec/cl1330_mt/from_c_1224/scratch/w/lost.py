from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
t = (R / 'state25.py').read_text('utf-8')
i = t.index("if case in ('c_pass', 'product'):\n")
j = t.index("print('failed=%d' % bad)")
t = t[:i] + """shutil.move(str(here / 'spare'), str(here / 'gone_for_good'))
code, _, said = entry()
check('the disk is not there: the parent says where to look', (code, said[-1]['category'], handed.exists()), (10, 'folder_absent', False))
(here / 'spare').mkdir(mode=0o700)
check('an empty folder in its place: said, named', (entry()[0], last_word(), last_said()['state'][:28], J(states()[-1])['changed'], J(states()[-1])['open'], handed.exists()),
      (10, 'acceptance_refused', 'the spare disk is not there:', ['F_endpoint_5'], [], False))
order()
chain(1, 1, True, 1, [], None, ['stage_01', 'finish_01'])
""" + t[j:]
for a, b in (("mount=(['write:F_endpoint:4'], ['die_at_handed']),\n", "mount=(['write:F_endpoint:4'], ['die_at_handed']), lost=(['write:F_endpoint:4'], ['die_at_handed']),\n"),
             ("'noroot', 'mount'):\n", "'noroot', 'mount', 'lost'):\n"), ("stages=0, mount=4)", "stages=0, mount=4, lost=4)"),
             ("After state24.py, for edit25. Usage: state25.py", "The one case 'lost', cut out of state25.py: the spare disk is lost for good, an empty folder stands in its place: a person, the record\non it is given up, the other tables go on. Usage: state25_lost.py")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(R / 'state25_lost.py').write_text(t, 'utf-8', newline='\n')
