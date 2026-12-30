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

log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')

import json
print('Administrative references only, original incoming instructions, same-thread handoffs. No tool outputs, no party contacted.')
keys=re.compile(r'\bT1\b|NDP(?:Net)?|cl1257|CL1330.T1|runtime\.accept|C341|products_sha256|AutoBot|CL436',re.I)
safe=re.compile(r'签收|收件|原岗|交接|首读|承接|受理|保管|委派|受托|接替|职责|代理|启动|报到|负责|接收|首颗|正式|派发|原端|原班|移交|核收|配置|行号|原折|产品|原序|来源|部署|入口|权限|接手|交还|同批')
skip=re.compile(r'受限|私|封存|密钥|真值|秘密|查看器|方向|标签|原表|研究数|逐窗|保密|数值|HTTPS?://|[0-9]\.[0-9]|[0-9]\s*(mm|毫米)|\.csv|\.tsv|\.bin|\.sqlite|donor|Dense|trace.cuts|受保护|单行|胜率|收益|结果表|性能|上界|增益|准确率|p值|舍入|置信|区间|评分|误差|差值',re.I)
with log.open('rb') as f:
    for i,b in enumerate(f,1):
        if i>=96154:break
        if not re.search(rb'(?i)NDP|T1|autobot|cl1257|runtime\.accept|C341|products_sha256|cl436',b): continue
        x=json.loads(b);p=x.get('payload',{})
        if p.get('type')=='user_message': msg=p.get('message','')
        elif p.get('type')=='message' and p.get('role')=='assistant' and p.get('phase')=='final_answer':
            msg='\n'.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        elif p.get('type')=='message' and p.get('role')=='user':
            msg='\n'.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        else:continue
        if '<environment_context>' in msg or 'MEMORY_SUMMARY' in msg:continue
        for ln in re.split('[。\n；]',msg):
            if skip.search(ln) or not keys.search(ln) or not safe.search(ln):continue
            s=re.sub(r'\S+[\\/]\S+|[A-Za-z0-9_.-]+\.(?:py|json|txt|md|jsonl)|[0-9a-fA-F]{8,}|\d{3,}|#[0-9]+','[...]',ln)
            if not keys.search(s):continue
            print('same-thread index',i,x.get('timestamp','')[:10],p.get('role','user'),s[:155])
print('Index only. Co-occurrence and quoted assignments do not establish formal custody.')
w=refs(fr(m,2310))
r=refs(duo(w,2097))
for i in (36,37,38,40):
    s=(r[9][0].name)
    print('prior origin reference only, via C2097',i,s)
rows=fr(r,2127)
for i,l in enumerate(rows,1):
    a=re.match(r'C09 (\d+) prior reference only',l)
    if a and int(a.group(1)) in [112,114,116,123,128,133,137,138,139,140,141,142,143,144,145,188]:
        print('C2127',i,'C09',a.group(1),'selected existing key names only',re.findall(r"\b(?:products_sha256|action_ids|environment\.py|entry\.py|ledger_2026100[678]|seed|scenario_id|config\.json|manifest|history|acted_counts|fold|folds|ACTION_IDENTITIES|products|deploy|receipt|accepted|commit|result|products_sha|accept|hashes|members)\b",l,re.I))
print('No lookup of any original administrative target. No payload or software inspected.')
