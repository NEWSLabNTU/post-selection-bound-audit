"""CL1301. PC-only names from approved evidence, no traversal or project imports."""
from pathlib import Path
import csv,hashlib,re,json
D=Path(__file__).resolve().parent
T=D.parent
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p):
    return p.read_text(encoding="utf-8-sig").splitlines()
def children(p):
    return {s[0][1:]:(T/s[2][3:],s[3]) for l in lines(p) if l.startswith("C") and
            len(s:=l.split(' | '))==4 and s[1] in ('sha','exec') and s[2].startswith('T5\\')}
links={'H00':(T/'cl1300_handoff_keyan10/HANDOFF_CL1300_KEYAN_10.md','b5aef779f1938fcf16f849ee328823930ea0158d293d71be0db9a8225f5e8cdf')}
def add(pre,base):
    p,h=links[base]
    if h and sha(p)!=h: raise ValueError('source mismatch '+base)
    for n,v in children(p).items(): links[pre+n]=v
add('H','H00')
for pre,num in zip('ABFPRDNMUV','05 03 06 07 08 11 12 18 09 24'.split()):
    links[pre+'00']=links['H'+num]
    add(pre,pre+'00')
def identify(k):
    p,h=links[k]
    if not p.resolve().is_relative_to(T) or re.search(r'(?i)truth|sealed|confirmation|真值|封存',str(p.relative_to(T))):
        raise ValueError('scope '+k)
    if h and sha(p)!=h: raise ValueError('digest '+k)
    return p
def doc(k): return lines(identify(k))
def row(k,n): return doc(k)[n-1]
def write_table(rel,rows):
    with (D/rel).open("x",encoding="utf-8",newline="") as f:
        csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
def direct(k,p,expected=None): links[k]=(p,expected)
direct("Q00",D/"REQUEST_CL1301.txt")
direct("Q01",T/"cl1225_owner_q6_and_boundary/OWNER_CL1225_Q6_DESIGN.txt")
direct("Q02",links['A31'][0].with_name('ho_pool.py'),row('A26',11).split()[0])
direct("Q03",links['A25'][0].with_name('model_adapter.py'))
direct("Q04",links['D00'][0].with_name('COST_CL1297_r2.tsv'))
direct("Q05",links['A26'][0].with_name('P1_WAIT2.txt'))
direct("Q06",T/"cl1299_wf241_independent/REVIEW_CL1299_WF241.md",links["H04"][1])
