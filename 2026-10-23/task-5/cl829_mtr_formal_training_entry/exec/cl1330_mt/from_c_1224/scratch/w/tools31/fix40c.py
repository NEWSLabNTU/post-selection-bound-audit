from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/run_refuse40.py')
t = p.read_text('utf-8')
for a, b in (("for name, why in (('acted_call', 'ValueError'), ('acted_write', 'OSError')):\n",
              "for name, why, says in (('acted_call', 'ValueError', 'absent'), ('acted_write', 'OSError', 'not readable, JSONDecodeError')):   # a write that fails leaves half a file\n"),
             ("check_records40.verdict(f)[:3], (1, ['F_acted: absent'], 'accepted'))", "check_records40.verdict(f)[:3], (1, ['F_acted: ' + says], 'accepted'))")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
