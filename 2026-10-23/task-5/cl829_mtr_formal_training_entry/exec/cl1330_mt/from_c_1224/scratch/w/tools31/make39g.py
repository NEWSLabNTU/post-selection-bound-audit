"""Last layer: message, driver of the affected tests only."""
import sys
sys.path.insert(0, str(__import__('pathlib').Path(__file__).parent))
import make39e as E
M = E.M
M.sub('check_records39.py', "seed, site, program or what has no definition for MTR", "seed, site, program, or what is not computed")
s = 'drive39.py'
M.sub(s, '"""Runs the whole acceptance on this PC, six processes at a time, one thread each; the scale test alone, and stores every output in records/r8/.\nUsage: drive39.py <new data folder> [another folder for the outputs]"""',
 '''"""Runs what supplement 05 and the last review touched, on this PC, one thread each, and stores every output in records/r9/:
three seeds from start to end, every seed with a fault, the joint step, the records, the refusals, the endpoint aggregates.
Not run again, because no line behind them changed: comparison with NDPNet's program and with the reference program, time and
memory, the original programs' own route (its output is taken from the data folder of version 38). See records/r8/.
Usage: drive39.py <new data folder> <data folder of version 38> [another folder for the outputs]"""''')
M.sub(s, "rec = here / (sys.argv[2] if len(sys.argv) > 2 else 'records/r8')\n", "before = Path(sys.argv[2]).resolve()\nrec = here / (sys.argv[3] if len(sys.argv) > 3 else 'records/r9')\n")
M.sub(s, "        's06_refused': (six, 'bad', 'raw'), 's07_refused': (seven, 'bad', 'raw'), 's08_refused': (eight, 'bad', 'raw'),\n        'x06': (six, 'good', 'six'), 'x07': (seven, 'good', 'six'), 'x08': (eight, 'good', 'six')}\n",
 "        's06_refused': (six, 'bad', 'raw'), 's07_refused': (seven, 'bad', 'raw'), 's08_refused': (eight, 'bad', 'raw')}\n")
M.sub(s, "MANY = {'many06': (six, 'good', 'raw'), 'many07': (seven, 'good', 'raw'), 'many08': (eight, 'good', 'raw')}         # 170 windows\nruns = {**MANY, **runs}\n",
 "runs = {'many06': (six, 'good', 'raw'), **runs}                       # 170 windows\n")
M.sub(s, "first = {'many_ref': ['run_memory38.py', *D('many_ref'), '6', 'good', '6', 'good', '6', 'good']}\nfirst.update({k: ['run_seed39.py', v[0], *D(k), '6', v[1], v[2], *v[3:]] for k, v in runs.items()})\n",
 "first = {k: ['run_seed39.py', v[0], *D(k), '6', v[1], v[2], *v[3:]] for k, v in runs.items()}\n")
t = M.T[s]
a = t.index("first['refA']")
b = t.index("second = ")
t = t[:a] + t[b:]
a, b = t.index("          'jointA': ["), t.index("          'records_refused'")
t = t[:a] + '''          'jointA': ['run_joint39.py', *D('jointA', 's06', 's07', 's08'), str(before / 'refA'), 'ppp'],
          'jointB': ['run_joint39.py', *D('jointB', 's06', 's07_refused', 's08'), str(before / 'refB'), 'prp'],
          **{'records' + s: ['run_records39.py', *D('s' + s, 'records' + s)] for s in ('06', '07', '08', '07_refused')},
''' + t[b:]
a, b = t.index("         'many_joint': ["), t.index("          'refuse': [")
t = t[:a].rstrip(' ') + "          'many_records': ['check_records39.py', *D('many06')],\n" + t[b:]
a = t.index("third = {'many_endpoint'")
b = t.index("'extraA'", a)
t = t[:a] + 'third = {' + t[b:]
t = t.replace("for k in ('streams', 'nowrite', 'refused', 'refused_nowrite', 'Cbroken', 'nocert', 'late', 'oncefail')}", "for k in ('streams', 'oncefail')}")
t = t.replace("for group in (first, second, third, {'scale': ['run_scale38.py']}):", "for group in (first, second, third):")
M.T[s] = t
if __name__ == '__main__':
    for name, x in M.T.items():
        (M.F / name).write_text(x, 'utf-8', newline='\n')
    print(M.T[s])
