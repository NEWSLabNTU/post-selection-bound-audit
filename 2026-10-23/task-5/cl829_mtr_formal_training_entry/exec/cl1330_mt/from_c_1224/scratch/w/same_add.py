from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/same23.py')
t = p.read_text('utf-8')
a = "print('while the labels are open, all the same:', ok)\n"
assert t.count(a) == 1
t = t.replace(a, """names = [q.relative_to(Q).as_posix() for q in (Q / 'code').rglob('*.py')] + ['rehearsal/%s.py' % k for k in ('generated41', 'hooks41', 'issue41', 'run_generated41', 'run41', 'direct41', 'programs41')]
old = lambda k: Q / 'records/before23' / k if (Q / 'records/before23' / k).exists() else Q / k
one = hashlib.sha256(json.dumps({k: hashlib.sha256(old(k).read_bytes()).hexdigest() for k in names}, sort_keys=True).encode()).hexdigest()
said, = {x.split()[1] for x in (Q / 'records/s13_look_a03_2.txt').read_text('utf-8').splitlines() if x.startswith('programs ')}
print('the version before is the one trial a03 ran:', one == said, one, len(names), 'files')
ok &= one == said
""" + a).replace("import hashlib\n", "import hashlib\nimport json\n")
p.write_text(t, 'utf-8', newline='\n')
