from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'code/store41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("""exist (POSIX is False: rehearsal only). A file that put() could not finish keeps its name and has no digest.
Every refusal is Refused(word): a fixed word, never a value or a name of a scene. A fault of the disk stays an OSError.\"\"\"""",
"""exist (POSIX is False: rehearsal only). When put() raises, the name is free again and what was written stands beside it
as <name>.unfinished_<k>; only a killed process can leave a part under the name itself.
Every refusal is Refused(word): a fixed word, never a value or a name of a scene. A fault of the disk stays an OSError, and a
name that exists is FileExistsError, one of them: the callers tell it apart.\"\"\"""")
sub("""    p = parent / name
    try:
        p.mkdir(mode=0o700)
    except FileExistsError:
        raise Refused('exists') from None
    private(p)
""", """    p = parent / name
    p.mkdir(mode=0o700)
    private(p)
""")
sub("""    try:
        return os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | EXTRA, 0o600), 'wb', 0)
    except FileExistsError:
        raise Refused('exists') from None
""", """    return os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | EXTRA, 0o600), 'wb', 0)
""")
sub("""def put(path, data):
    need(type(data) is bytes and data, 'bytes')
    with create(path) as f:
        write_all(f, data)
        os.fsync(f.fileno())
    sync(Path(path).parent)
    return sha(data)
""", """def aside(p):
    k = 1
    while os.path.lexists(p.with_name('%s.unfinished_%d' % (p.name, k))):
        k += 1
    try:
        os.rename(p, p.with_name('%s.unfinished_%d' % (p.name, k)))
    except OSError:
        pass


def put(path, data):
    need(type(data) is bytes and data, 'bytes')
    p = Path(path)
    f = create(p)
    try:
        with f:
            write_all(f, data)
            os.fsync(f.fileno())
        sync(p.parent)
    except BaseException:
        aside(p)
        raise
    return sha(data)
""")
sub("""        need(not os.path.lexists(to), 'exists')
""", """        need(not os.path.lexists(to), 'name_taken')
""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
