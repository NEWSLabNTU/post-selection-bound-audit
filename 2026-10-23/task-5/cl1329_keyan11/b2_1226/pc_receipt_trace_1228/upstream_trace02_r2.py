from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md','5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde','14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f')
schedule=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

import re
B=D.parent
def refs(lines):
    out={}
    for s in lines:
        z=s.split(' | ')
        if len(z)==4 and z[1]=='sha' and z[2].startswith('T5\\') and re.fullmatch('C[0-9]+',z[0]):
            out[int(z[0][1:])]=(T/z[2][3:],z[3])
    return out
def proof(p,h):
    b=read(p,h)
    print('CITATION',p.relative_to(T),'|',h)
    return b
def fr(c,k):
    return proof(*c[k])
def duo(c,k):
    p,h=c[k]
    r,t=c[k+1]
    ck('adjacent',p.with_name('CLAIMS_'+p.stem+'.txt')==r,True)
    lines=pair(p,h,t)
    print('CITATION',p.relative_to(T),'|',h)
    print('CITATION',r.relative_to(T),'|',t)
    return lines
ban=re.compile(r'Dense|donor|private|restricted|secret|航站|受限|密文|查看器|/home/|/mnt/|trace.cuts|\.sqlite|\.bin|\.npy|\.npz|\.pkl|\.parquet|\.h5|MTR|ssh_log|\.tsv|保密|sealed',re.I)
def short(lines,idx):
    for i,l in enumerate(lines,1):
        if i not in idx or ban.search(l):continue
        print(i,re.sub(r'[0-9a-f]{10,}','<id>',l))
def prev(lines):
    for k,(p,_) in refs(lines).items():
        if ban.search(str(p)) or p.suffix.lower() not in ('.md','.txt','.json'): continue
        if p.name.startswith('CLAIMS_') or 'scan_' in p.name:continue
        print('admin locator only',k,p.relative_to(T))
m=refs(doc)

fields=refs(fr(m,1922))
work=refs(fr(m,2310))
prior=refs(fr(m,1812))
admin=refs(fr(m,1996))
sub=refs(duo(fields,1855))
for num in (1808,1810):
    ck('matching parent and child paths and pins C'+str(num),sub[num],fields[num])
    fields[num+1]=sub[num+1]
for k in (1808,1810,1855,2097,1970):
    c=fields if k in (1808,1810,1855) else (work if k==2097 else admin)
    lines=duo(c,k)
    for i,s in enumerate(lines,1):
        if s.startswith(chr(96)*3+'claims'):break
        if ban.search(s) or re.search('Wayformer|封存|保管人|标签数|#10471|已停目标|数值表',s,re.I):continue
        if (k==1808 and i not in [24,66]) or (k==1810 and i not in [36,37,38,42,43,44,53,54,55]) or (k==1855 and i not in [28,29,30,31,51,53,57,71]) or (k==2097 and i not in [24,26,28,40,42]) or (k==1970 and not re.search('NDP|AutoBot',s)): continue
        print('scope',k,i,re.sub(r'[0-9a-f]{8,}|[A-Za-z]:[^ ]+|[-+]?\d+\.\d+','<omitted>',s)[:450])
    if k in [1808,1810,1970]:
        for j,(p,h) in refs(lines).items():
            if p.suffix in ['.txt','.md','.json'] and 'records' not in p.parts and not ban.search(str(p)) and not p.name.startswith('CLAIMS_') and j not in (13,27,1800,1801):print('admin reference',k,j,p.name)
s=fr(prior,460)
for j,(p,h) in refs(s).items():
    if j in [49,53,98,4,44,7,9]:
        if not ban.search(str(p)):print('original administrative index',j,p.name,'name only')
print('No underlying object opened. Index rows identify possible evidence only.')
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')

import json
print('Only earlier exchanges on this thread, administrative clues, no tool calls or results')
case=re.compile(r'NDP(?:Net)?|T1|AutoBot|cl1257|CL1330.T1|runtime\.accept|C341|products_sha256',re.I)
a=re.compile(r'签收|受理|首读|交接|接收|保管|接手|核收|T1|正式部署|接替|批准|收件|原岗|首颗|初读|职责|受托|移交')
no=re.compile(r'受限|私|封存|密钥|真值|秘密|查看器|方向|标签|原表|研究数|逐窗|保密|数值|HTTPS?://|[0-9]\.[0-9]|[0-9]\s*(mm|毫米)|/|\\|\.csv|\.tsv|\.bin|\.sqlite|donor|Dense|trace.cuts|受保护|单行|[A-Fa-f0-9]{24,}',re.I)
with log.open('rb') as f:
    for i,b in enumerate(f,1):
        if i>=101347:break
        if not re.search(rb'(?i)NDP|T1|autobot|cl1257|runtime\.accept|C341|products_sha256',b):continue
        obj=json.loads(b)
        p=obj.get('payload',{})
        if p.get('type')=='user_message':msg=p.get('message','')
        elif p.get('type')=='message' and (p.get('role') in ['user','codex_app'] or p.get('phase')=='final_answer' or p.get('author')=='codex_app'):
            msg='\n'.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        else:continue
        if '<environment_context>' in msg:continue
        for line in re.split(r'[。\n；]',msg):
            if case.search(line) and a.search(line) and not no.search(line):
                print('admin clue',i,obj.get('timestamp','')[:10],p.get('role','user'),line[:165])
print('Pre-dispatch thread through L101346, nondispositive administrative clues only.')
