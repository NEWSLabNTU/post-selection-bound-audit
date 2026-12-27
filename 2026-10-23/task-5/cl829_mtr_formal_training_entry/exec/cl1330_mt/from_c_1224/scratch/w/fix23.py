from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/edit23.py')
t = p.read_text('utf-8')
for a, b in (
 ("item12=x and x['handed']['item12'] or (head('F_projection')['document'].get('donor_sequence') or {}).get('item12_sha256') if staged.kept(got, 'F_projection') else None)), None",
  "item12=(x and x['handed']['item12']) or donors)), None"),
 ("    lost = passed and 'C' not in got\n", "    lost = passed and 'C' not in got\n    donors = (head('F_projection')['document'].get('donor_sequence') or {}).get('item12_sha256') if staged.kept(got, 'F_projection') else None\n"),
 ("change('parent41.py',\n", """change('parent41.py',
 ("import POSIX, fresh, need, private, put,", "import POSIX, fresh, named, need, private, put,"),
 ('''if its process died
         after all its records were sealed, it is only closed: the acceptance is run on them and the hand-over is written
''', '''if its process died
         after F and F_product were sealed, it is only closed: the acceptance is run on what is sealed and the hand-over is written;
         what is missing, C too, is left to a person
'''),
"""),
):
    assert t.count(a) == 1, (t.count(a), a[:70])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
