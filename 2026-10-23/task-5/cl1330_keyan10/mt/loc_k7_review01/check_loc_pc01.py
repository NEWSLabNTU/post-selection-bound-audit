"""PC only. Original ad-hoc line counter matched sha only. It missed the two exec lines C06/C07.
This independent check matches both literal types with no change in scope. No remote call."""
import hashlib
from pathlib import Path
from datetime import datetime
import re,os
T = Path.cwd()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,x,y):
    print(k,'expected',y,'observed',x,flush=True)
    if x!=y: raise ValueError(k)
def receipt(doc,claims,count):
    lines=claims.read_text(encoding='utf8').splitlines()
    check('last',lines[-1],'RESULT: PASS')
    check('document',lines[1],'draft sha256 after fill: '+sha(doc))
    matches=[s for s in lines if re.match(r'^C[0-9]+ ',s)]
    check('count',len(matches),count)
    rows=[s for s in doc.read_text('utf8').splitlines() if re.match(r'^C[0-9]+ \| (sha|exec) \|',s)]
    check('document count',len(rows),count)
    result={}
    for i,(src,obs) in enumerate(zip(rows,matches),1):
        label,kind,name,expected=src.split(' | ')
        key='C%02d'%i
        check(key+' label',label,key)
        if kind not in ('sha','exec') or not name.startswith('T5\\'): raise ValueError(key)
        p=T/name[3:]
        if not p.resolve(strict=True).is_relative_to(T): raise ValueError(key)
        check(key+' receipt',obs,f'{key} {kind} {p} expected {expected} | observed {expected} | MATCH')
        check(key+' contents',sha(p),expected)
        result[i]=p
    return result
print(datetime.now().astimezone().isoformat())
d=T/'cl_mainline_operations_20261222'
g=d/'MTR07_LOC_K7_01.md'
c=d/'CLAIMS_MTR07_LOC_K7_01.txt'
check('claims',sha(c),'84715c763d6b6878f92eb6f58ed20d5d924202a1f9c60a57e1c43edb716a162d')
check('approval',sha(g),'39172f02c574142b97f539c408603791af687b82b1cf42d42f5900bdaa6ccb3b')
p=receipt(g,c,28)
check('request',sha(p[6]),'908379f7b10d3f1a3df2287e56283f7632aef4cff019d301f6553c62c35e2450')
check('proposal pass',p[5].read_text('utf8').splitlines()[-1],'RESULT: PASS')
check('proposal hash',p[5].read_text('utf8').splitlines()[1],'draft sha256 after fill: '+sha(p[4]))
for i,expected_n in [(9,3),(10,5)]:
    sub=p[i].read_text('utf8').splitlines()
    check(p[i].name,len(sub),expected_n)
    for s in sub:
        x,k=s.split('  ')
        file=T/k
        if not file.resolve(strict=True).is_relative_to(p[6].parent): raise ValueError(k)
        check(k,sha(file),x)
lines=p[11].read_text('utf8').splitlines()
check('simulation before',lines[1],'SOURCE '+sha(p[12]))
check('simulation after',lines[-2],'AFTER '+sha(p[12]).upper())
check('simulation rc',lines[-1],'EXIT 0')
check('twelve and two','header, ledger and 12 unique buffers expected 14 observed 14' in lines,True)
check('faults',sum("expected {'match': False" in s for s in lines),10)
for s in lines:
    if ' expected ' in s:
        k,y=s.split(' expected ',1)
        x,z=y.split(' observed ',1)
        check(k,z,x)
out=p[17].parent/'mt07_MT07NU118_20261222_A01_LOC_K7_01.txt'
check('PC reservation exists',os.path.lexists(out),False)
print('PC ONLY',datetime.now().astimezone().isoformat())
