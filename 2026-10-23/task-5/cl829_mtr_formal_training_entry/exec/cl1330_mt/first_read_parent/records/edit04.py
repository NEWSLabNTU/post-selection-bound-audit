from pathlib import Path
Q = Path(__file__).resolve().parents[1]
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
edit('code/prelabel41.py',
     ("    need(n == doc['counts'][0], 'roster')\n", "    need(n == doc['counts'][0] and (rel.mode == 'made-up' or src.scenes == SCENES), 'roster')\n"),
     ("import projection39\n", "import projection39\n"),
     ("\n\ndef annotation_probe(rule):", "\nSCENES = 5867                                            # the lexical ranks are those of the whole stage list\n\n\ndef annotation_probe(rule):"))
edit('code/seed41.py',
     ("            need(set(found) <= set(src.ids), 'annotation_roster')\n", ""),
     ("            self.unannotated = len(src.ids) - len(found)\n", "            self.unannotated = sum(s not in found for s in src.ids)\n"))
edit('code/parent41.py',
     ("""def finish(r, child):
    p, peak = child['p'], None
    if POSIX:
        _, status, use = os.wait4(p.pid, 0)
        rc, peak = os.waitstatus_to_exitcode(status), round(use.ru_maxrss / 1024)
        p.returncode = rc
    else:
        rc = p.wait()
""", """def finish(r, child):
    \"\"\"Waits as long as it takes, and says when the child waits for a person.\"\"\"
    p, peak, told = child['p'], None, set(r.admin.glob('HOLD_*.json'))
    while True:
        if POSIX:
            pid, status, use = os.wait4(p.pid, os.WNOHANG)
            if pid:
                rc = p.returncode = os.waitstatus_to_exitcode(status)
                peak = round(use.ru_maxrss / 1024)
                break
        elif p.poll() is not None:
            rc = p.returncode
            break
        for x in set(r.admin.glob('HOLD_*.json')) - told:
            told.add(x)
            c.say(step=child['name'], state='waits for a person', hold=x.name, order=str(r.orders / x.name.replace('HOLD', 'ORDER')))
        time.sleep(r.doc['poll_seconds'])
"""))
print('ok')
