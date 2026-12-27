from pathlib import Path
import sys,json,hashlib,re
D=Path(__file__).resolve().parents[1]
T=D.parent
W=D/'work'
F=T/'cl_mainline_next_20261216'
N=F/'NEXT_KEYAN10_20261216.md'
R=F/'CLAIMS_NEXT_KEYAN10_20261216.txt'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def t(p):return p.read_text('utf-8-sig')
def j(p):return json.loads(p.read_bytes())
def claims(p):return {k:(T/a,d) for k,a,d in re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})',t(p),re.M)}
c=claims(N)
def p(i):return c['C%02d'%i][0]
def v(i,a=1,b=0):
 x=p(i) if type(i)==int else i
 print('\n'.join(str(k)+' '+s for k,s in enumerate(t(x).splitlines(),1) if k>=a and (not b or k<=b)))
def verify():
 assert h(N)=='0d4b4e8a6b60f4edae265effae0c823439cde2800847507a70ceeb2d07e52cb8' and len(c)==24
 assert h(N) in t(R) and 'flags: 0' in t(R) and t(R).strip().endswith('RESULT: PASS')
 for k,(x,d) in c.items(): assert h(x)==d and d in t(R),k
 print('PASS',len(c),h(N),h(R))
wf=p(12).parent
ssh=p(20).parents[1]
if __name__=='__main__': verify()
