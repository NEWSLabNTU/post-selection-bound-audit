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

import json,re
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
print('Codex current thread only',log)
marker='CUSTODY_AND_ROOT_CONTINUE_20261228.md'.encode('utf-8')
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
fn=re.compile(r'(?i)[A-Za-z0-9_.-]+\.(?:py|md|txt|jsonl|json|tsv|sh|js|csv|bin|sqlite)\b')
k=re.compile(r'\bC[0-9]{2,5}\b')
possible=[]
start=end=calls=0
with log.open('rb') as f:
    limit=f.seek(0,2)
    # Same active thread, start at the previously captured byte boundary after L102722.
    f.seek(680611240)
    for j,b in enumerate(f,102723):
        if f.tell()>limit:break
        if not start:
            if marker not in b:continue
            start=j
        end=j
        row=json.loads(b).get('payload',{})
        if row.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(row.get('input',row.get('arguments','')))
        print(j,row.get('name','?'),'file_tokens',sorted(set(fn.findall(arg))),
              'binding_tokens',sorted(set(k.findall(arg))),
              'lexical_hits',risk.findall(arg))
        if '--script' in arg or 'ssh_log.py' in arg: possible.append(j)
        calls+=1
ck('dispatch marker seen',bool(start),True)
ck('tool calls seen',calls>0,True)
print('range',start,end,'calls',calls,'bytes-at-snapshot',limit)
print('review as possible wrapper references',possible)
print('CustodyRootContinue28 same thread PC evidence only. A mention of a wrapper or a file name is not evidence of invocation or access.')
print('Lexical scan only. Review flagged words manually. Indirection, implicit reads, subsequent calls need manual additions.')
