from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
('"""Everything below an entry, no link followed: files, folders, links, bytes. A link','"""Everything below an entry, no link followed: files, folders, links, bytes, files with several names, all paths. A link'),
("    names = {}\n    todo = [long(p)] if kind","    names, known = {}, {same(p)}\n    todo = [long(p)] if kind"),
("        return 1, 0, 0, s.st_size, names\n","        return 1, 0, 0, s.st_size, names, known\n"),
("                k, s = kind(e.path)\n                if k == 'link':\n                    for t in leads(e.path)","                k, s = kind(e.path)\n                known.add(same(e.path))\n                if k == 'link':\n                    for t in leads(e.path)"),
("    return files, folders, links, size, names\n","    return files, folders, links, size, names, known\n"),
("        *got, more = look(p)\n","        *got, more, _ = look(p)\n"),
("def remove(p, log, names):\n","def remove(p, log, names, known):\n"),
("how many names a file with several still has. True when it is gone.","how many names a file with several still has;\n    known: what was there at the count right before, anything else stays. True when it is gone."),
("    seen = []\n","    if same(p) not in known:\n        log['left'].append('%s: written after the count' % short(p))\n        return False\n    seen = []\n"),
("all([remove(q, log, names) for q in below])","all([remove(q, log, names, known) for q in below])"),
("got.extend(look(q)[:4]), p, log)","got.extend(look(q)), p, log)"),
("elif got == want:\n                    gone = remove(p, log, names)","elif got[:4] == want:\n                    gone = remove(p, log, names, got[5])"),
("now %s' % (p, want, got))\n                note","now %s' % (p, want, got[:4]))\n                note"),
("that entry stays whole and is named, and the next one follows.","that entry stays whole and is named, and the next one follows. What is written into it\n     even later stays as well and is named."),
)
ch('try_delete.py',("x = world()\nduring(x, 'c d.txt'","""x = world()
during(x, 'deep\\\\b.bin', lambda: put(x.base / 'w/one/自造数据 与 空格/late.txt', b'late'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('something written into an entry while it goes: it stays and is named, everything else goes', (rc, x.did, [z.split('\\\\')[-1] for z in r['left']], (x.base / 'w/one/自造数据 与 空格/late.txt').read_bytes(), (x.base / 'w/one/自造数据 与 空格/c d.txt').exists(), (x.base / 'w/two').exists()),
    (2, True, ['late.txt: written after the count'], b'late', False, False))
x = world()
during(x, 'c d.txt'"""))
