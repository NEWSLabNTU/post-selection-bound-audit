from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/seed41.py'
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
sub("""                  stream=stream(), independent=(row for row in c.second_view(src, seed, truth.y)))""",
    """                  stream=stream(), independent=second())""")
sub("""            yield from c.formal(src, seed, pair, y, truth.selected)
        view""", """            yield from c.formal(src, seed, pair, y, truth.selected)

        def second():
            yield from c.second_view(src, seed, truth.y)
        view""")
sub("""    seed = int(sys.argv[3])
    try:
        need(seed in c.SEEDS, 'seed')
        s = Seed(c.release(sys.argv[1], sys.argv[2]), seed)
        sys.exit(s.run())
    except Exception as e:
        c.say(step='seed', seed=seed, state='refused, nothing spent', **c.fault(e))
        sys.exit(10)
""", """    seed, s = int(sys.argv[3]), None
    try:
        need(seed in c.SEEDS, 'seed')
        s = Seed(c.release(sys.argv[1], sys.argv[2]), seed)
        rc = s.run()
    except BaseException as e:
        if s and s.truth.opened:
            s.wait('unexpected', ('end',), fault=c.fault(e))
            sys.exit(20)
        c.say(step='seed', seed=seed, state='refused, nothing spent', **c.fault(e))
        sys.exit(10)
    sys.exit(rc)
""")
p.write_text(t, 'utf-8', newline='\n')
p = p.with_name('common41.py')
t = p.read_text('utf-8')
sub("""    \"\"\"States, seeds and categories only.\"\"\"
    print(wire(dict(at=clock(), **what)).decode(), end='', flush=True)
""", """    \"\"\"States, seeds and categories only. A line that cannot be written ends nothing.\"\"\"
    try:
        print(wire(dict(at=clock(), **what)).decode(), end='', flush=True)
    except OSError:
        pass
""")
p.write_text(t, 'utf-8', newline='\n')
print('done')
