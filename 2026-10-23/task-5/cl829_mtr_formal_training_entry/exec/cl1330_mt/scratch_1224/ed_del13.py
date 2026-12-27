from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
def ch(n,*pairs):
    p=D/n; t=p.read_text('utf-8')
    for a,b in pairs:
        assert t.count(a)==1,(n,t.count(a),a[:80]); t=t.replace(a,b)
    p.write_text(t,'utf-8',newline='\n')
ch('template_delete.py',
 ("something of it is gone afterwards, that is said by name.","something of it is gone afterwards, that is said by name. A link among it that leads into the list stops everything before anything is removed."),
 ("def written(p):\n","def stays_inside(p):\n    for x in leads(p):\n        need(inside(x, BASE), 'a link that leads out: %s -> %s' % (short(p), x))\n\n\ndef written(p):\n"),
 ("                    for t in leads(e.path):\n                        need(inside(t, BASE), 'a link that leads out: %s -> %s' % (short(e.path), t))\n","                    stays_inside(e.path)\n"),
 ("free_on_the_drive=shutil.disk_usage(BASE).free), others","free_on_the_drive=shutil.disk_usage(BASE[:3]).free), others"),
 ("def tried(do, p, log):","""def inhabited(p):
    \"\"\"What is still in a folder that could not go, five names at most.\"\"\"
    try:
        with os.scandir(long(p)) as it:
            x = sorted(e.name for e in it)
        return ', in it: %s%s' % (', '.join(x[:5]), ' and %d more' % (len(x) - 5) if len(x) > 5 else '') if x else ''
    except OSError:
        return ''


def tried(do, p, log):"""),
 ("log['left'].append('%s: %s' % (short(p), type(e).__name__))","log['left'].append('%s: %s%s' % (short(p), type(e).__name__, inhabited(p) if e.winerror == 145 else ''))"),
 ("        k, s = kind(q)\n        still(os.path.dirname(q))\n","        k, s = kind(q)\n        if k == 'link':\n            stays_inside(q)                              # also one that was not there at the count: it stops the rest\n        still(os.path.dirname(q))\n"),
 ("        if k == 'link':\n            for x in leads(q):\n                need(inside(x, BASE), 'a link that leads out: %s -> %s' % (short(q), x))\n        key","        key"),
 ("        before, others = state()\n","        before, others = state()\n        for q in others:\n            if others[q] == 'link':\n                need(not any(same(t) == same(x[0]) or inside(t, x[0]) for t in leads(q) for x in ENTRIES), 'a link that stays leads into the list: ' + q)\n"),
 ("but something in it is another size or time","but something in it has another name, size or time"),
 ("            end.update(why='the look afterwards failed: %s: %s' % (type(e).__name__, e), free_on_the_drive=shutil.disk_usage(BASE).free)\n            time.sleep(1)\n",
  "            end['why'] = 'the look afterwards failed: %s: %s' % (type(e).__name__, e)\n            try:\n                end['free_on_the_drive'] = shutil.disk_usage(BASE[:3]).free\n                time.sleep(1)\n            except BaseException:                        # nothing may keep the receipt from its end\n                pass\n"))
ch('try_delete.py',
 ("'another size or time' in r['left'][0]","'another name, size or time' in r['left'][0]"),
 ("x = world()\nreal = os.fsync\n","""# the states of the third review
x = world()
during(x, 'three.dat', lambda: shutil.move(x.base, x.w / 'moved_away'))
rc, said = run(x)
r = receipt(x)[-1]
say('the whole scratch folder is gone before the look afterwards: the receipt has its end, not called nothing removed', (rc, r['well'], r['after']['entries_there'], len(r['not_in_the_list_and_gone']) > 0, (x.w / 'moved_away/stays/small.txt').exists()), (2, False, 0, True, True))
x = world()
x.m.shutil = type('s', (), dict(vars(shutil), disk_usage=staticmethod(lambda p, n=[0]: n.__setitem__(0, n[0] + 1) or (shutil.disk_usage(p) if n[0] == 1 else 1 / 0))))
rc, said = run(x)
say('the free space cannot be asked afterwards: the receipt has its end', (rc, receipt(x)[-1]['well'], receipt(x)[-1]['after'], 'ZeroDivisionError' in receipt(x)[-1]['why']), (2, False, None, True))
x = world()
os.mkdir(x.base / 'w/one/z')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\\\a.txt', lambda: _winapi.CreateJunction(str(x.out), str(x.base / 'w/one/z/leads_out')))
out = tree(x.out)
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a link to the outside made while its entry goes: the rest stops', (rc, x.did, 'leads out' in r['stopped'], tree(x.out) == out, (x.base / 'w/two/read_only.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True, True))
x = world()
during(x, 'deep\\\\b.bin', lambda: (shutil.move(x.base / 'w/one/自造数据 与 空格', x.out / 'moved'), _winapi.CreateJunction(str(x.out / 'moved'), str(x.base / 'w/one/自造数据 与 空格'))))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a folder whose turn comes later is moved out, a link in its place: the rest stops', (rc, x.did, 'leads out' in r['stopped'], (x.out / 'moved/c d.txt').exists(), (x.base / 'three.dat').exists()), (2, True, True, True, True))
x = world()
during(x, 'ro_dir\\\\x.txt', lambda: put(x.base / 'w/two/ro_dir/late.txt', b'late'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a new file in a folder that was listed already: it stays and is named', (rc, x.did, (x.base / 'w/two/ro_dir/late.txt').read_bytes(), [z.split('\\\\')[-1] for z in r['left']], (x.base / 'three.dat').exists()), (2, True, b'late', ['ro_dir: OSError, in it: late.txt'], False))
x = world()
after_look(x, lambda: os.rename(x.base / 'w/one/a.txt', x.base / 'w/one/renamed.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a file renamed between the two looks: the entry stays whole', (rc, (x.base / 'w/one/renamed.txt').exists(), (x.base / 'w/one/deep/b.bin').exists(), 'another name, size or time' in r['left'][0]), (2, True, True, True))
stops('a link that stays leads into the list', lambda x: _winapi.CreateJunction(str(x.base / 'w/one/deep'), str(x.base / 'stays/into_one')), 'leads into the list')
stops('a link that stays leads to an entry itself', lambda x: _winapi.CreateJunction(str(x.base / 'w/two'), str(x.base / 'stays/to_two')), 'leads into the list')
x = world()
real = os.fsync
"""))
