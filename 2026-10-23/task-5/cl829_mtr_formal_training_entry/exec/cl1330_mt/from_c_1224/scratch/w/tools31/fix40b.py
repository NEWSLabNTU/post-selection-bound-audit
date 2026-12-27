from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
def sub(name, *pairs):
    t = (F / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:90])
        t = t.replace(a, b)
    (F / name).write_text(t, 'utf-8', newline='\n')
sub('run_endpoint40.py', ("saved['acted']['S'][i], saved['acted']['N6'][i]", "saved['acted']['S|F0'][i], saved['acted']['N6|F0'][i]"),
    ("[0 < sum(z) < d.n for z in saved['acted'].values()]", "[0 < sum(saved['acted'][k]) < d.n for k in ('S|F0', 'N6|F0')]"))
# both tries took a name each, whether the record failed when formed or when written
sub('run_refuse40.py', ("for name, why, late in (('acted_call', 'ValueError', 'F_acted_2'), ('acted_write', 'OSError', 'F_acted_3')):\n",
                        "late = 'F_acted_3'                              # the first two names were used up by the two tries, whichever way they failed\nfor name, why in (('acted_call', 'ValueError'), ('acted_write', 'OSError')):\n"))
