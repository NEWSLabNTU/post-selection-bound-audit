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
import re,json
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
marker=('科研（11）同批上机前清单增补。T5'+chr(92)+'cl_mainline_coord_resume_20261226'+chr(92)+'takeover'+chr(92)+'CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md').encode()
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|ssh|scp|curl|wget)(?![\w.-])')
first=last=0
calls=[]
with log.open('rb') as f:
    for n,b in enumerate(f,1):
        last=n
        if not first and (marker in b.replace(b'\\\\',b'\\') or '科研（11）同批上机前清单增补。'.encode() in b):first=n
        if not first or b'call"' not in b:continue
        try: item=json.loads(b)['payload']
        except (ValueError,KeyError): continue
        if not isinstance(item,dict) or item.get('type') not in ('custom_tool_call','function_call'):continue
        arg=str(item.get('input',item.get('arguments','')))
        words=sorted(set(m.group() for m in risk.finditer(arg)))
        names=sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|ps1|jsonl)\b',arg)))
        calls.append((n,item.get('name'),words,names))
print('Codex own record',log,'range',first,last,'calls',len(calls))
for c in calls: print('operation',*c)
print('Lexical hits include quoted regex and source strings. Manual expansion in delivered premise section. Expected no destructive command.')
