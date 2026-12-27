from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/edit23.py')
t = p.read_text('utf-8')
i = t.index("    donors = (head('F_projection')")
j = t.index("item12=(x and x['handed']['item12']) or donors)), None\n") + len("item12=(x and x['handed']['item12']) or donors)), None\n")
t = t[:i] + '''    donors = (head('F_projection')['document'].get('donor_sequence') or {}).get('item12_sha256') if staged.kept(got, 'F_projection') else None
    base = x['handed'] if x else dict(seed=seed, index=read_json(r.path('PRELABEL', seed))['index'], record_error=None, item12=None, unrecorded={},
                                      failure=failed.get('C', 'the_process_ended') if lost else None)
    base = dict(base, receipts=got, item12=base['item12'] or donors,
                unrecorded={a: k for a, k in {**failed, **base['unrecorded']}.items() if named(a) and a != 'C' and a not in got})
    return dict(release=r.rel.sha, seed=seed, handed=base, folders=[str(f) for f in folders], unannotated=x['unannotated'] if x else 'not known',
                open=still + (['C'] if lost and not x and 'C' not in failed else []), unlogged=sorted(set(got) - set(logged)), made='from the sealed files'), None
''' + t[j:]
p.write_text(t, 'utf-8', newline='\n')
