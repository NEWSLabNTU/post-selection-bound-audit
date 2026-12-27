from pathlib import Path
D=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive')
p=D/'template_delete.py'; t=p.read_text('utf-8')
def ch(*pairs):
    global t
    for a,b in pairs:
        assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
ch(("            if tried(lambda q: got.__setitem__(slice(None), (written(q), *look(q))[1:]), p, log):\n","            if tried(lambda q: got.__setitem__(slice(None), once_more(q)), p, log):\n"),
   ("            got, gone = [], False\n","            got = []\n"),
   ("                    gone = remove(p, log, names, got[5])\n","                    remove(p, log, names, got[5])\n"),
   ("            gone = gone and not os.path.lexists(long(p))\n","            gone = not os.path.lexists(long(p))\n"),
   ("def remove(p, log, names, known):\n",'''def once_more(p):
    """An entry when it is its turn."""
    os.lstat(long(p))                                    # not there any more: somebody else took it
    written(p)
    return look(p)


def remove(p, log, names, known):
'''))
p.write_text(t,'utf-8',newline='\n')
p=D/'try_delete.py'; t=p.read_text('utf-8')
a=t.index("x = world()\nn_state, st = [0], x.m.state\n"); b=t.index("x = world()\nrc, said = run(x, 'delete', SHA.upper()")
t=t[:a]+'''def failing(x, times, error=OSError(13, 'made up')):
    n_state, st = [0], x.m.state

    def state():
        n_state[0] += 1
        if 1 < n_state[0] <= 1 + times:
            raise error
        return st()
    x.m.state = state


for times, error, want in ((2, OSError(13, 'made up'), (0, True, True, True, 9 - 1)), (9, OSError(13, 'made up'), (2, False, False, True, 8)), (9, KeyboardInterrupt(), (2, False, False, True, 8))):
    x = world()
    failing(x, times, error)
    rc, said = run(x)
    r = receipt(x)[-1]
    say('the look afterwards fails %d times, %s' % (times, type(error).__name__), (rc, bool(r['after']), r['well'], type((r['after'] or r)['free_on_the_drive']) is int, r['removed']['files']), want)
x = world()
after_look(x, lambda: held(x.base / 'stays', 1.5))
x.m.ENTRIES, keep = x.m.ENTRIES[2:], x.m.ENTRIES
rc, said = run(x)
say('a folder beside the list is in use for a moment at the look afterwards', (rc, receipt(x)[-1]['after']['entries_there']), (0, 0))

# the states of the second review
x = world()
during(x, 'deep\\\\b.bin', lambda: put(x.base / 'w/one/自造数据 与 空格/c d.txt', b'a new result'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('new content in an old file after the count: it stays and is named', (rc, x.did, [z.split('\\\\')[-1] for z in r['left']], (x.base / 'w/one/自造数据 与 空格/c d.txt').read_bytes(), (x.base / 'w/two').exists()), (2, True, ['c d.txt: written after the count'], b'a new result', False))
x = world()
after_look(x, lambda: put(x.base / 'w/one/a.txt', b'A' * 1000))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('an old file written anew with the same length between the two looks: the entry stays whole', (rc, (x.base / 'w/one/a.txt').read_bytes() == b'A' * 1000, (x.base / 'w/one/deep/b.bin').exists(), 'another size or time' in r['left'][0], (x.base / 'w/two').exists()), (2, True, True, True, False))
x = world()
put(x.out / 'fake/b.bin', b'must stay')


def let_go_and_swap():
    q = held(x.base / 'w/one/deep/b.bin', 1.2)

    def later():
        q.wait()
        time.sleep(.05)
        for _ in range(200):
            try:
                os.rename(x.base / 'w/one/deep', x.out / 'moved')
                break
            except OSError:
                time.sleep(.002)
        _winapi.CreateJunction(str(x.out / 'fake'), str(x.base / 'w/one/deep'))
    threading.Thread(target=later).start()


during(x, 'deep\\\\b.bin', let_go_and_swap)
rc, said = run(x)
time.sleep(.5)
r = receipt(x)[-1]['removed']
say('a folder swapped for a link to the outside while a file in it is waited for: nothing outside goes', ((x.out / 'fake/b.bin').read_bytes(), rc), (b'must stay', 2))
x = world()
deep = L(x.base / 'w/two') + '\\\\d' * 1400
os.makedirs(deep)
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
rc, said = run(x)
r = receipt(x)[-1]
say('folders 1,400 deep: whatever comes, the receipt has its end, and it is not called nothing removed', (rc in (0, 2), 'well' in r, (r['removed']['stopped'] or 'none')[:14], (x.base / 'w/one').exists()), (True, True, 'RecursionError', False))
x = world()
during(x, 'w\\\\two', lambda: put(str(x.base / 'w') + '\\\\half_\\ud83d.txt', b'x'))
rc, said = run(x)
say('a name beside the list that is no proper text', (rc, receipt(x)[-1]['well'], len(receipt(x)[-1]['not_in_the_list_new_or_changed'])), (0, True, 1))
x = world()
os.link(x.base / 'w/one/a.txt', x.base / 'w/one/z_second.txt')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\\\a.txt', lambda: os.unlink(x.base / 'w/one/a.txt'))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('one of two names is taken away by somebody: named, the rest goes', (rc, x.did, r['stopped'], [z.split('\\\\')[-1] for z in r['vanished']], [os.path.lexists(p) for p in x.paths]), (2, True, None, ['a.txt'], [False] * 3))
x = world()
os.link(x.base / 'w/one/a.txt', x.base / 'w/one/z_second.txt')
x.m.ENTRIES = [(p, *x.m.look(p)[:4]) for p in x.paths]
during(x, 'one\\\\a.txt', lambda: os.link(x.base / 'w/one/a.txt', x.out / 'third.txt'))
rc, said = run(x)
say('a file gets one name more while the entry goes: it stops', (rc, 'another name' in receipt(x)[-1]['removed']['stopped'], (x.out / 'third.txt').exists()), (2, True, True))
x = world()
during(x, 'c d.txt', lambda: (os.chmod(x.base / 'w/two/read_only.txt', stat.S_IWRITE), [os.unlink(x.base / 'w/two' / z) for z in ('read_only.txt', 'second_name.txt')], os.rmdir(x.base / 'w/two/to_empty'), os.unlink(x.base / 'w/two/ro_dir/x.txt'), os.chmod(x.base / 'w/two/ro_dir', stat.S_IWRITE), os.rmdir(x.base / 'w/two/ro_dir'), os.rmdir(x.base / 'w/two')))
rc, said = run(x)
r = receipt(x)[-1]['removed']
say('a whole entry is taken away before its turn: named, the next one goes', (rc, r['stopped'], [z.split('\\\\')[-1] for z in r['vanished']], (x.base / 'three.dat').exists()), (2, None, ['two'], False))
x = world()
real = os.fsync
n_sync = [0]


def fsync(fd):
    n_sync[0] += 1
    if n_sync[0] == 8:                                   # head, two for each of the three entries, then the end
        raise OSError(28, 'made up')
    return real(fd)


x.m.os = type('o', (), dict(vars(os), fsync=staticmethod(fsync)))
rc, said = run(x)
say('the last line of the receipt fails: not called well', (rc, 'could not be closed' in ' '.join(said), 'NOT ALL WELL' in said[-1]), (2, True, True))


class Gone(io.StringIO):
    def write(self, s):
        raise OSError(22, 'made up')


x = world()
with contextlib.redirect_stdout(Gone()):
    rc = x.m.main(['delete', SHA, str(x.w / 'words.txt')])
say('nobody reads the output any more: the run goes on to its end', (rc, receipt(x)[-1]['well'], [os.path.lexists(p) for p in x.paths]), (0, True, [False] * 3))
q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(SCRIPT)], capture_output=True, text=True, encoding='utf-8')
say('the file itself, started without anything: exit 1', (q.returncode, q.stdout.strip(), q.stderr), (1, 'STOPPED, nothing removed: Stop: usage', ''))
'''+t[b:]
p.write_text(t,'utf-8',newline='\n')
