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
doc=pair(A/'RESOURCE_RULE_PARALLEL_20261228.md','ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d','643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3')

log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')

import re,json
p=A/'FOUR_ROLES_20261226_2030.md'
r=p.with_name('CLAIMS_'+p.stem+'.txt')
if r.is_file():
    v=r.read_text('utf-8-sig').splitlines()
    ck('tail',v[-1],'RESULT: PASS')
    x=p.read_bytes()
    ck('draft',v[1],'draft sha256 after fill: '+hashlib.sha256(x).hexdigest())
    for i,row in enumerate(x.decode('utf-8-sig').splitlines(),1):
        if row.startswith(chr(96)*3+'claims'):break
        for part in re.split('(?<=[。；])',row):
            if not re.search(r'同首选|上界|配对带|科研[（(]11|第九节|四项合成|锁首|核源|开发集',part):continue
            if re.search('Dense|借菜单|私|受限|/|\\\\|清单原值|单行|[a-fA-F0-9]{16,}',part,re.I):continue
            print('handover',i,part[:250])
print('Current thread administrative receipts only, no restricted records followed')
watch=re.compile('已收|已交|上界|配对带|未收|待核收|核源|原批|未派|原序|同首选|另办|实际入口|门源|四格|补位|确认|开工|独立签收|原保管|未授权|实际接|交接|核收|本机候选|第三批')
with log.open('rb') as f:
    end=f.seek(0,2)
    f.seek(0)
    for j,b in enumerate(f,1):
        if j<96100:continue
        if j>101360 or f.tell()>end:break
        item=json.loads(b).get('payload',{})
        if item.get('type')!='message' or item.get('role')!='assistant' or item.get('phase')!='final_answer':continue
        m='\n'.join(c.get('text','') for c in item.get('content',[]) if isinstance(c,dict))
        if 97535<j<98471:
            print('custody interval, administrative flags only',j,[k for k in ('取到','相符','已还槽','交还','已归还','已取回','一行','已阅','已还','未取') if k in m])
            continue
        print('final',j)
        for part in re.split('[。；\n]',m):
            if not watch.search(part) or re.search('Dense|借菜单|私|受限|密文|单行|查看器|/|\\\\|[a-fA-F0-9]{16,}|\\d+\\.\\d+|[+-]?[0-9]+\\s*mm',part,re.I):continue
            print('reply',j,part[:230])
print('This is an outgoing report index, not evidence of coordinator acceptance')
