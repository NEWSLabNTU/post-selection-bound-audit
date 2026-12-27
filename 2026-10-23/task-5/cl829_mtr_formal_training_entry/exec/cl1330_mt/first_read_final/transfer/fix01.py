from pathlib import Path
p = Path(__file__).with_name('receive241.py')
t = p.read_text('utf-8')
for a, b in (("""def wait(path, what):
    t0 = told = time.time()
    while not path.exists():
""", """def wait(ready, what):
    t0 = told = time.time()
    while not ready():
"""),
 ("    if not wait(marks / (name + '.LIST.json'), name + ' list'):", "    if not wait((marks / (name + '.LIST.json')).exists, name + ' list'):"),
 ("""    k = 0
    while True:
        came = done / ('%s.%04d.came.json' % (name, k))
        mark, whole = marks / ('%s.%04d.json' % (name, k)), marks / (name + '.ALL.json')
        if whole.exists() and k >= json.loads(whole.read_bytes())['pieces']:
            return 1
        if not came.exists():
            while not mark.exists():
                if whole.exists() and k >= json.loads(whole.read_bytes())['pieces']:
                    return 1
                if not wait(mark if not whole.exists() else whole, '%s piece %d' % (name, k)):
                    return 0 if (HERE / 'STOP').exists() else 6
""", """    k, whole = 0, marks / (name + '.ALL.json')
    over = lambda: whole.exists() and k >= json.loads(whole.read_bytes())['pieces']
    while True:
        came, mark = done / ('%s.%04d.came.json' % (name, k)), marks / ('%s.%04d.json' % (name, k))
        if over():
            return 1
        if not came.exists():
            if not wait(lambda: mark.exists() or over(), '%s piece %d' % (name, k)):
                return 0 if (HERE / 'STOP').exists() else 6
            if not mark.exists():
                return 1
""")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
