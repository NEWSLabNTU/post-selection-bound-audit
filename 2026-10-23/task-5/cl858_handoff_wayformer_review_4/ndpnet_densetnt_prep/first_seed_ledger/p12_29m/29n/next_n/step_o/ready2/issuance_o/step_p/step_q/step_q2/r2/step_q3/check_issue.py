from pathlib import Path
import types,hashlib,json,inspect,ast
D=Path(__file__).resolve().parent
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def get(n,h):
    b=(D/n).read_bytes()
    eq(n,hashlib.sha256(b).hexdigest(),h)
    return b
def deny(k,f):
    try:f()
    except ValueError as e:r=str(e)
    else:r='accepted'
    eq(k,r,'support-hold')
get('PLAN_ISSUE.txt','5a376dd6ce96eea1e7ead07bd54889a4c2a50313509fbc3033f568b7e79a59b6')
ps=get('dispatch3.ps1','401ecb1f8f086271b933dd11d5452a2b6bcda1098216a31b4f5b4c0d28255ab3')
b=get('support_bind.py','d405e04d236f620754ef6a8a545c3f109189e5ddb6ae578361d974c2d1d26336')
B=types.ModuleType('offline')
B.__file__=str(D/'support_bind.py')
exec(compile(b,B.__file__,'exec'),vars(B))
eq('resolved holder', (D.parents[6]/'preflight/hold.ps1').is_file(),True)
get('support_only.sh',B.REQUEST)
expected=B.parse(get('READBACK.json',B.REPLY))
eq('declared files',len(expected),9)
eq('single wrapper call',ps.count(b'& $python -I -B -X utf8 $instanceQ'),1)
refs={'C7601':['sha','fixture','x'],'C7602':['exec','fixture','y']}
row=B.FIXED+['1','2','[C7601]','[C7602]']
eq('shape',B.terms(row,1,refs,refs),2)
deny('changed request',lambda:B.terms(row,1,dict(refs,C7601=['sha','fixture','z']),refs))
raw=b'fixture\n'
out=json.dumps(dict(state='SUPPORT_READ_BACK',files=expected,bytes=99295,time_ns=1)).encode()
meta=dict(n=1,host=B.HOST,start='a',end='b',request_sha256=B.h(raw),rc=0,stdout_sha256=B.h(out),stderr_sha256=B.h(b''))
m=json.dumps(meta).encode()
parts={'request.txt':b'fixture\r\n','stdout.txt':out,'stderr.txt':b'','meta.json':m,'index.jsonl':m+b'\n'}
eq('private receipt',B.post(raw,parts,expected,0),None)
deny('changed stdout',lambda:B.post(raw,dict(parts,**{'stdout.txt':out+b'!'}),expected,0))
print('RESULT: PASS')
