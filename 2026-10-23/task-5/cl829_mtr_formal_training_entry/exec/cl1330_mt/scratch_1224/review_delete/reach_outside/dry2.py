"""More dry cases, on the helpers of dry.py (removals are recorded, nothing is deleted). Usage: dry2.py <new folder name>"""
import ast, os, re, sys
from pathlib import Path
src = (Path(__file__).resolve().parent / 'dry.py').read_text('utf-8')
exec(compile(src.split('\nfor part in (part1')[0], 'dry.py', 'exec'))      # helpers only, without running its parts

print('A  chain whose end is not there: L (in the list) -> scratch/stays/J/soon, J (in BASE, not in the list) -> outside, outside/soon renamed')
x = World('chain_gone')
J(x.out, x.base / 'stays/J'); os.mkdir(x.out / 'soon'); J(x.base / 'stays/J/soon', at(x))
x.count(); print('   while the aim is there:', *x.check())
os.rename(x.out / 'soon', x.out / 'soon_renamed')
r = x.check(); print('   after the aim was renamed:', *r)
print('   leads():', [own(z) for z in x.m.leads(str(at(x)))], '| J leads to', own(os.readlink(x.base / 'stays/J')))
if r[0] == 'PASSES':
    lg = dict(files=0, folders=0, links=0, left=[], stopped=None); x.m.remove(x.paths[0], lg)
    print('   recorded calls outside of BASE:', x.outside(), '| calls on the link:', [(c[0], own(c[1])) for c in x.calls if c[1].endswith('\\L')])

print('B  leads() for a junction written with the volume name of D:')
x = World('volume_text'); mklink_volume(x, ''); print('   ', [own(z) for z in x.m.leads(str(at(x)))])

print('C  a link that Windows refuses to remove (recorder raises PermissionError for the link only)')
x = World('link_refused'); J(x.base / 'stays', at(x)); x.count(); print('   check', x.check()[0])
rec = x.m.os.rmdir
def refuse(p):
    if p.endswith('\\L'): raise PermissionError(13, 'refused', p[4:])
    rec(p)
x.m.os.rmdir = refuse
lg = dict(files=0, folders=0, links=0, left=[], stopped=None)
try: x.m.remove(x.paths[0], lg); print('    goes on, left:', lg['left'])
except OSError as e: print('    remove() raises', type(e).__name__, '-> main() line 229 ends the whole loop; left:', lg['left'], '| counted', lg)

print('D  the real list, read as text only')
rows = [ast.literal_eval(l.strip().rstrip(',')) for l in (HERE.parent / 'real_list.txt').read_text('utf-8').splitlines() if l.strip()]
b = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad' + '\\'
low = [r[0].lower() for r in rows]
print('   rows', len(rows), '| rows with one file and no folder', sum(r[1] == 1 and r[2] == 0 for r in rows), '| fewest files', min(r[1] for r in rows), '| links', sum(r[3] for r in rows), 'in', sum(r[3] > 0 for r in rows), 'rows',
      '| not below BASE', sum(not r[0].startswith(b) for r in rows), '| twice', len(low) - len(set(low)), '| nested', sum(p != q and p.startswith(q + '\\') for p in low for q in low),
      '| below 10 MB', sum(r[4] < 10_000_000 for r in rows), '| below 10 MiB', sum(r[4] < 10 * 2**20 for r in rows), '| odd letters', [r[0] for r in rows if not re.fullmatch(r'[A-Za-z]:(\\[A-Za-z0-9_]+)+', r[0])])
