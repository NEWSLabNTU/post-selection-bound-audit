from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records')
p = R / 'state24.py'
t = p.read_text('utf-8')
for a, b in (
 ("    chain(0, 1, True, 2, [], None, ['stage_01'])", "    chain(1, 1, True, 1, [], None, ['stage_01'])        # all is written; check_extra40 takes the window names from the F journals and refuses this one"),
 ("the journal of F damaged: an order; the joint step does not need it\n", "the journal of F damaged: an order; the joint tables are written, their acceptance refuses\n"),
 ("    chain(1, 1, True, 1, ['C'], None, ['stage_01'])", "    chain(0, 1, True, 3, ['C'], None, ['stage_01'])     # 3 = complete for F, C of a passing seed not there"),
 ("J(states()[-1])['folders'] and [Path(f).name for f in J(states()[0 if case == 'noroot' else -1])['folders']] + (['finish_02'] if case == 'noroot' else []))", "['stage_01', 'finish_01', 'finish_02'])"),
):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
