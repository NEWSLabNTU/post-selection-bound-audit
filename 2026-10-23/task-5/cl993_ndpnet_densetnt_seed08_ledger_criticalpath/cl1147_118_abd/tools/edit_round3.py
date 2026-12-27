"""Edits of my own drafts after PC test abd_t3 (before any run on 118):
  speed_d.py   a speed is only given when all k processes were at work together for at least 60 s; otherwise exit 2
  waiter.sh    the dry run is run through the file audit, as in the read-only trial
  standin_n0.py  DenseTNT stand-in writes window end times 20 s apart, so that there is a common interval
  test_scripts.py  the audit stand-in also takes '-'; test_checkers.py one more case (processes that did not overlap)"""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
E = {'code/speed_d.py': [("    each = [(at(t, c, b) - at(t, c, a)) / (b - a) for t, c in cur]\n", "    if b - a < 60:\n        print('SPEED processes were not at work together for 60 s', k, round(b - a, 1)); sys.exit(2)\n    each = [(at(t, c, b) - at(t, c, a)) / (b - a) for t, c in cur]\n"),
                         ("a process with another number ends this script with code 2.\n", "a process with another number ends this script with code 2,\nand so does a common working time of all k processes under 60 s.\n")],
     'code/waiter.sh': [('"$PY" -B "$J/code/dryrun_abd.py"; rc=$?', '"$PY" -B "$J/code/run_audited.py" - "$J/code/dryrun_abd.py"; rc=$?')],
     'tools/standin_n0.py': [("rows = [json.loads(x) for x in T.read_text().splitlines()]\n", "rows = [json.loads(x) for x in T.read_text().splitlines()]; T0 = time.time()\n"),
                             ("setup=0.0001, time=time.time())", "setup=0.0001, time=time.time() if a.model == 'ndpnet' else T0 + 20 * rows.index(r) + 1)")],
     'tools/test_scripts.py': [("\\nopen(sys.argv[1],'x').write(", "\\n(sys.stdout if sys.argv[1]=='-' else open(sys.argv[1],'x')).write(")],
     'tools/test_checkers.py': [("s = json.loads((W / 's1.json').read_text()); print(", "q.write_text(json.dumps(dict(r, arms=dict(N1_0=dict(rows=r['arms']['N1_0']['rows'] + 1))))); q = JJ / 'runs/d_k2_p1/timing.jsonl'; L = [json.loads(x) for x in q.read_text().splitlines()]\nfor x in L:\n    if 'time' in x: x['time'] += 1e5\nq.write_text(''.join(json.dumps(x) + '\\n' for x in L)); case('D two processes that did not overlap', run(J / 'code/speed_d.py', JJ, W / 's3.json'), 2)\ns = json.loads((W / 's1.json').read_text()); print(")]}
for f, ed in E.items():
    p = H / f; s = p.read_bytes().decode()
    for a, b in ed:
        assert s.count(a) == 1, (f, a, s.count(a)); s = s.replace(a, b)
    E[f] = s
for f, s in E.items():
    (H / f).write_bytes(s.encode())
print('ok')
