"""Edit 21: edit 19 called traceback.extract_tb with an argument it does not have, so a broken C became a failed stage; found by run41 F_moved and state26.
And look41.py: a parent that died while its seed went on to the end (reviewer, walk 5)."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
TODO = {
 'code/staged_r11.py': [
  ("import json\nimport traceback\nimport numpy as np\n", "import json\nimport numpy as np\n"),
  ("""                            where=[[t.filename.replace('\\\\','/').rsplit('/',1)[-1],t.lineno,t.name] for t in traceback.extract_tb(e.__traceback__,lookup_lines=False)][-6:])
""", """                            where=places(e.__traceback__)[-6:])
"""),
  ("""class Rows:
""", """def places(t):
    out=[]
    while t:
        out.append([t.tb_frame.f_code.co_filename.replace('\\\\','/').rsplit('/',1)[-1],t.tb_lineno,t.tb_frame.f_code.co_name])
        t=t.tb_next
    return out

class Rows:
"""),
 ],
 'watch/look41.py': [
  ("""     5   a step has no EXIT and its process is not there
""", """     5   a step has no EXIT, its process is not there and its seed is not handed over
"""),
  ("""Every exit but 0 is an event""", """Of several the first in the order 3, 8, 7, 5, 4 is given; all are printed. Every exit but 0 is an event"""),
  ("""            codes += [5] * (there is False and not out.exists())
""", """            codes += [5] * (there is False and not out.exists() and not (a / ('HANDED_%s.json' % name[:-3])).exists())
"""),
  ("""            if last is None:
                continue                                 # handed over a moment ago, the parent has not written EXIT yet
""", """            if last is None:
                argv = [tuple(read(p)[0]['argv']) for p in a.glob('START_%s_*.json' % s)]
                if alive is None or any(x in alive for x in argv) or time.time() - (a / ('HANDED_%s.json' % s)).stat().st_mtime < 60:
                    continue                             # handed over a moment ago, the parent has not written EXIT yet
                lines.append('seed %s: no EXIT, because the parent died while the seed went on; HANDED closed "%s". The owner says whether that stands for it' % (s, h['closed']))
"""),
  ("    return lines, min(codes, default=0), reached\n", "    return lines, next((x for x in (3, 8, 7, 5, 4) if x in codes), 0), reached\n"),
 ],
 'watch/test_watch41.py': [
  ("""r = cut('waits', 'close',""", """# on Linux the process list is there; here the look is asked with one that is empty, and with one that holds the seed
import look41
r = cut('plain', 'orphan', later + ('EXIT_20261006',))
os.utime(r / 'admin/HANDED_20261006.json', (1, 1))
argv = tuple(json.loads((r / 'admin/START_20261006_01.json').read_bytes())['argv'])
for what, alive, want in (('the seed is there, its parent died', {argv}, (0, False)), ('the seed is over, its parent had died', set(), (7, True))):
    look41.processes = lambda: alive
    lines, code, _ = look41.look(r)
    check(what, (code, any('no EXIT, because the parent died' in x for x in lines)), want)

r = cut('waits', 'close',"""),
  ("import json\nimport shutil\n", "import json\nimport os\nimport shutil\n"),
 ],
}
for name, pairs in TODO.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:120])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))
