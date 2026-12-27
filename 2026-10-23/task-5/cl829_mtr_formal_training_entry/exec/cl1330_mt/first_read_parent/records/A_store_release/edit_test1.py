from pathlib import Path
p = Path(__file__).with_name('test_release.py')
t = p.read_text('utf-8')
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a)
    t = t.replace(a, b)
sub("""def arguments(d, **more):
    return dict(dict(now_ns=time.time_ns(), code_root=Path(d['code_root']), host=d['host'], uid=d['uid'], interpreter=Path(sys.executable)), **more)


def ask(d, **more):
    \"\"\"What check() says to this document.\"\"\"
""", """HERE = {}                                                                 # what the running process is, whatever a document says


def arguments(d=None, **more):
    return dict(dict(HERE, now_ns=time.time_ns()), **more)


def ask(d, **more):
    \"\"\"What check() says to this document.\"\"\"
""")
sub("""path, h, base = new('base')
""", """path, h, base = new('base')
HERE.update(code_root=(T / 'base' / 'code').resolve(), host=socket.gethostname(), uid=os.getuid() if os.name == 'posix' else 0, interpreter=Path(sys.executable))
""")
sub("import os\nimport subprocess\n", "import os\nimport socket\nimport subprocess\n")
sub("""posix, r.POSIX = r.POSIX, True                                             # the PC plays a system with users
""", """posix, r.POSIX = r.POSIX, True                                             # the PC plays a system with users
actual = dict(HERE)
HERE.update(host=r.HOST, uid=r.UID)
""")
sub("""dict(real, host='pc'), {}, 'host')""", """dict(real, host='pc'), dict(host='pc'), 'host')""")
sub("""dict(real, uid=1000), {}, 'host')""", """dict(real, uid=1000), dict(uid=1000), 'host')""")
sub("""        r.POSIX = posix
""", """        r.POSIX = posix
        HERE.update(actual)
""")
sub("""    if expected is None:
        check('%s = %r, while the process says the right one' % (place, value), ask(dict(base, **{place: value}), **{place: base[place]}), 'host')
    else:
        check(""", """    check(""")
sub("('host', 'other', None), ('uid', 5, None)", "('host', 'other', 'host'), ('uid', 5, 'host')")
sub("""opened = [p for p, x in walk(t) if x == r.OPEN]
""", """opened = [p for p, x in walk(t) if x == r.OPEN]
HERE.update(host=r.HOST, uid=r.UID)
r.POSIX = True
""")
sub("""check('one of them left open in a document that is otherwise complete', filled, [])
""", """check('one of them left open in a document that is otherwise complete', filled, [])
r.POSIX = posix
HERE.update(actual)
""")
sub("""word(r.check, p2, h2, **arguments(d))""", """word(r.check, p2, h2, **arguments(d, code_root=(T / 'again' / 'code').resolve()))""")
sub("""'accepted')
end()""", """'accepted')
end()""")
sub("""% len(d['code']), word(r.check, p, h, **arguments(d))""", """% len(d['code']), word(r.check, p, h, **arguments(d, code_root=(Q / 'code').resolve()))""")
sub("""p, h, **arguments(d))), ('other'""", """p, h, **arguments(d, code_root=(T / 'again' / 'code').resolve()))), ('other'""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
