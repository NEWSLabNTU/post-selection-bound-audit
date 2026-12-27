from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/edit23.py')
t = p.read_text('utf-8')
for a, b in (
 ("""if its process died
         after all its records were sealed, it is only closed: the acceptance is run on them and the hand-over is written
''', '''if its process died
         after F and F_product were sealed, it is only closed: the acceptance is run on what is sealed and the hand-over is written;
         what is missing, C too, is left to a person
""", """if its process died
          after all its records were sealed, it is only closed: the acceptance is run on them and the hand-over is written
''', '''if its process died
          after F and F_product were sealed, it is only closed: the acceptance is run on what is sealed and the hand-over is written;
          what is missing, C too, is left to a person
"""),
 ("""    lines = list(told(r, seed))
""", """    logged, failed = {}, {}
    for e in told(r, seed):
        if e['event'] == 'sealed':
            logged.setdefault(e['arm'], set()).add(e['sha256'])
        else:
            failed[e['arm']] = e['kind']
"""),
 ("""    for arm, h in got.items():
        need(h in {e['sha256'] for e in lines if e['event'] == 'sealed' and e['arm'] == arm} or not any(e['event'] == 'sealed' and e['arm'] == arm for e in lines), 'records_changed')
""", """    need(all(h in logged.get(arm, {h}) for arm, h in got.items()), 'records_changed')
"""),
 ("""    passed, failed = head('F_product')['gate']['pass'], {e['arm']: e['kind'] for e in lines if e['event'] == 'failed'}
""", ""),
 ("    lost = passed and 'C' not in got\n", "    lost = head('F_product')['gate']['pass'] and 'C' not in got\n"),
 ("unlogged=sorted(a for a in got if not any(e['event'] == 'sealed' and e['arm'] == a for e in lines)),", "unlogged=sorted(set(got) - set(logged)),"),
):
    assert t.count(a) == 1, (t.count(a), a[:70])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
