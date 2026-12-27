from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:70]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
("        except FileNotFoundError as e:                   # somebody else took it away\n            log['left'].append('%s: %s' % (short(p), type(e).__name__))\n","        except FileNotFoundError:                        # somebody else took it away\n            log['vanished'].append(short(p))\n"),
("    if not tried(lambda q: seen.append(kind(q)), p, log):\n        return False\n","    if not tried(lambda q: seen.append(kind(q)), p, log):\n        return not os.path.lexists(long(p))\n"),
("        if not tried(names_in, p, log):\n            return False\n","        if not tried(names_in, p, log):\n            return not os.path.lexists(long(p))\n"),
("    if not tried(go, p, log):\n        return False\n","    if not tried(go, p, log):\n        return not os.path.lexists(long(p))\n"),
("log, well = dict(files=0, folders=0, links=0, left=[], stopped","log, well = dict(files=0, folders=0, links=0, left=[], vanished=[], stopped"),
("not log['left'] and after","not log['left'] and not log['vanished'] and after"),
("'left', len(log['left']), 'all well'","'left', len(log['left']), 'taken by others', len(log['vanished']), 'all well'"),
)
p=D/'try_delete.py'; t=p.read_text('utf-8')
a=t.index("def during(x, at, do):"); b=t.index("def swap(x):")
t=t[:a]+'''def during(x, at, do):
    """do() at the moment the removal, not the look before it, comes to this path."""
    f, g, x.did, x.deep = x.m.kind, x.m.remove, False, 0

    def kind(p):
        r = f(p)
        if x.deep and x.m.short(p).endswith(at) and not x.did:
            x.did = True
            do()
        return r

    def remove(*a):
        x.deep += 1
        try:
            return g(*a)
        finally:
            x.deep -= 1
    x.m.kind, x.m.remove = kind, remove


'''+t[b:]
a=t.index("x = world()\nafter_look(x, lambda: during(x, 'deep"); b=t.index("x = world()\nduring(x, 'w\\\\two', lambda: (put(x.base / 'w/log.txt'")
t=t[:a]+'''x = world()
during(x, 'deep\\\\b.bin', lambda: os.unlink(x.base / 'w/one/自造数据 与 空格/c d.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a file that somebody else takes away in the middle is named, everything else goes', (rc, x.did, [z.split('\\\\')[-1] for z in r['vanished']], r['left'], [os.path.lexists(p) for p in x.paths]), (2, True, [], [], [False] * 3) if r['files'] == 8 else (2, True, ['c d.txt'], [], [False] * 3))
'''+t[b:]
p.write_text(t,'utf-8',newline='\n')
