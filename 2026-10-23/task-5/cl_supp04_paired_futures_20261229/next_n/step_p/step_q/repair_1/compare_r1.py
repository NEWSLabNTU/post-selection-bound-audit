"""Compare unchanged observations and the independent administrative registry."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from intake_q import rec,sha,check,t5
parent=here.parent
old=parent/'records'
print('comparison',sha(Path(__file__)))
for name,expected in [('checks.txt','987c1914d44d63e8da33ceda344a92fdc5b15b36ddc0397f63d569289521e93c'),
                      ('field_map_q.tsv','c3c21156cea90f3bbb1ac41ad64d030dc6ffcb7d429fe9b22a3b6d50ee480df0')]:
    check(name,sha(old/name),expected)
check('current',sha(rec/'checks.txt'),'9cd26e4ebbeed165982f05cd936350d8583942563fbb4d08b4242076a3442731')
check('freeze',sha(rec/'freeze.txt'),'12629f7fa96a9eb3dc190427256d3d1d19239ebc52e5f5b710205e20de455ebd')
for row in (rec/'freeze.txt').read_text('utf8').splitlines():
    f,h=row.split()
    check('after '+f,sha(t5/f),h)
def lines(p):
    return p.read_text('utf-8-sig').splitlines()
def cases(folder):
    return [line for line in lines(folder/'checks.txt') if line.startswith('case ')]
before,after=cases(old),cases(rec)
check('old observation count',len(before),134)
check('same observation lines',sum(x==y for x,y in zip(before,after)),134)
check('number sequence',[int(line.split()[1]) for line in after]==list(range(1,273)),True)
check('returned suite',lines(rec/'checks.txt')[-1],'RESULT: PASS')
check('guard suite',lines(rec/'guard.txt')[-1],'RESULT: PASS')
a,b=lines(old/'field_map_q.tsv'),lines(rec/'registry_q.tsv')
print('header alignment by position',a[0],b[0])
check('field body lengths',(len(a)-1,len(b)-1),(876,876))
check('equal field rows',sum(x==y for x,y in zip(a[1:],b[1:])),876)
check('unique field positions',len({tuple(x.split('\t')[:3]) for x in b[1:]}),876)
check('one repaired guard',sum('set(fields).intersection(' in row for row in lines(here/'check_cell_q.py')),1)
print('RESULT: PASS')
