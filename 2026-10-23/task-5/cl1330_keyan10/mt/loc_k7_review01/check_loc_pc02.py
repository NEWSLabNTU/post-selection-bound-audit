"""PC only. Fresh authorization 02. Preserve the rejected 01 unchanged.
Same full validation plus seven additional evidence files and the new local name.
No remote calls, dispatch or file creation."""
import json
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
g=d/'MTR07_LOC_K7_02.md'
c=d/'CLAIMS_MTR07_LOC_K7_02.txt'
check('claims',sha(c),'72be0a3ab653c67688043f576dc656d42017895c6b30d7e0955d4aa307b58ccb')
check('approval',sha(g),'0b330b280db1cc9e42d86eef93d087af6b7548143dc8f6318f29f7fd0dfa00b8')
p=receipt(g,c,35)
check('executables',[s[:3] for s in g.read_text('utf8').splitlines() if ' | exec | ' in s and s.startswith('C')],['C06','C07'])
auth=json.loads(p[29].read_bytes())
check('account',auth['thread'],'01a2374b-9adf-7122-8e4f-82852e1ca366')
check('old issue stopped',auth['previous_stop'],'MT07NU118_20261222_A01_LOC_K7_01')
check('direct question',auth['source'][0]['id'],'call_38c45634aa864feab7c7a7b759a4d2c4')
check('direct reply',auth['source'][1]['id'],'01a29c3b-724c-7952-a0dd-6fad6f601a63')
check('role',auth['source'][1]['role'],'userMessage')
check('authorization',auth['source'][1]['text'],'我授权')
check('comment',p[6].read_text('utf8').splitlines()[3],'# '+auth['previous_stop']+', only upon separate approval')
check('new issue in document','MT07NU118_20261222_A01_LOC_K7_02' in g.read_text('utf8'),True)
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
out=p[17].parent/'mt07_MT07NU118_20261222_A01_LOC_K7_02.txt'
check('PC reservation exists',os.path.lexists(out),False)
print('PC ONLY',datetime.now().astimezone().isoformat())
