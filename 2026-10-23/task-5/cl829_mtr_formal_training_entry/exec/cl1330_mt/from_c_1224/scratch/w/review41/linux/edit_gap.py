from pathlib import Path
H = Path(__file__).resolve().parent
p = H / 'gap_module.py'
t = p.read_text('utf-8')
t = t.replace("                if a['how'] == 'TERM':\n                    os._exit(143)\n                raise KeyboardInterrupt\n",
              "                signal.raise_signal(getattr(signal, 'SIG' + a['how']))\n").replace('import os, sys', 'import signal, sys')
assert 'raise_signal' in t
p.write_text(t, 'utf-8', newline='\n')
p = H / 'gap_run.py'
t = p.read_text('utf-8')
t = t.replace('"""Usage: gap_run.py TERM|INT      then the same line a second time"""', '"""Usage: gap_run.py TERM|INT [repaired]      prelabel, seed 06, seed 06 again"""')
t = t.replace("import issue41\n", """import shutil
code = Q / 'code'
if sys.argv[2:] == ['repaired']:
    code = HERE / 'code_repaired'
    if not code.exists():
        shutil.copytree(Q / 'code', code)
        q = code / 'seed41.py'
        x = q.read_text('utf-8')
        loop = '''            for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):
                if hasattr(signal, s):
                    signal.signal(getattr(signal, s), signal.SIG_IGN)
'''
        first = '''            source = labels41.attach(r.rel, src.files, self.seed)
'''
        assert x.count(loop) == x.count(first) == 1
        q.write_text(x.replace(loop, '').replace(first, first + loop), 'utf-8', newline='\\n')
    sys.path.insert(0, str(code))
    import release41
import issue41
""", 1)
t = t.replace("Q / 'code', parts", "code, parts").replace("str(Q / 'code/parent41.py')", "str(code / 'parent41.py')").replace("for n in (1, 2):", "for n, what in enumerate(('prelabel', '20261006', '20261006')):").replace("sha, 'all']", "sha, what]")
p.write_text(t, 'utf-8', newline='\n')
