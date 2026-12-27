from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/run_big40.py')
t = p.read_text('utf-8')
a = "    d.check('projection, item 12b and endpoints complete', [x['status'] for x in (r.projection, r.profile, r.endpoint)], ['complete'] * 3)\n"
assert t.count(a) == 1
p.write_text(t.replace(a, """    d.check('projection, endpoints, and item 12b of three seeds on both sides complete',
            [x['status'] for x in (r.projection, r.endpoint, *r.profile['seeds'].values(), *r.profile['certificate'].values())], ['complete'] * 8)
"""), 'utf-8', newline='\n')
