"""30G item 4. Administrative step zero and v4 thread delta only. No analysis imports."""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf8")
rec=Path(__file__).resolve().parent
q=rec.parent.parent
t5=q.parents[7]
tc=t5/'cl_mainline_coord_resume_20261226/takeover'
current=tc/'AUX_PRODUCE_30G.md'
claim=tc/'CLAIMS_AUX_PRODUCE_30G.txt'
session=Path(sys.argv[1])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p): return p.read_text(encoding='utf-8-sig').splitlines()
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
items={}
def mark(p,role,part):
    items[p]=(role,part)
def matches(p,h,part):
    check(str(p),sha(p),h)
    mark(p,'premise',part)
def pair(p,r):
    check(r.name+' adjacent',p.parent==r.parent and r.is_file(),True)
    a=lines(r)
    check(r.name+' end',a[-1],'RESULT: PASS')
    check(r.name+' digest',a[1],'draft sha256 after fill: '+sha(p))
def pick(p,numbers,part):
    rows={}
    for row in lines(p):
        v=row.split(' | ')
        if len(v)==4 and v[1]=='sha' and v[0].startswith('C') and v[0][1:].isdigit():
            i=int(v[0][1:])
            if i in numbers:
                f=t5/Path(v[2]).relative_to('T5')
                matches(f,v[3],part)
                rows[i]=f
    check(p.name+' selected references',sorted(rows),sorted(numbers))
    return rows
print('tool',sha(Path(__file__)))
pair(current,claim)
matches(current,'5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2','1')
matches(claim,'2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008','1')
a=pick(current,(7012,7013,7014,8446,8447,8448,8449,8277,8278,8438),'1,2')
for n in (8446,8448,8277): pair(a[n],a[n+1])
for row in lines(a[7013]):
    k,h=row.split()
    matches(Path('C:/Users/12254/.codex/skills')/k/'SKILL.md',h,'1')
check('current item',sum(v.startswith('四、补充 04 原岗') for v in lines(current)),1)
b=pick(a[8277],(11,16,*range(21,31),43,44,46,48,49),'2')
c=pick(a[8277],(51,53,54,56,58,59),'3')
check('previous acceptance',lines(c[53])[-1],'RESULT: PASS')
check('session',session.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
raw=session.read_bytes().splitlines()
msg=json.loads(raw[2835])['payload']['output']
for s in ('01a278fd-4f4d-72d1-9018-7cd1f5bd5826','接第四项共用程序',sha(current),sha(claim)):
    check('record 2836 '+s,msg.count(s),1)
print('Previous inventory',c[58],c[56],'1-2750. Current tool messages 2751 through',len(raw))
danger=re.compile(r"""(?i)(?<![\w.])(?:rm|rmdir|del|rd|erase|unlink|remove-item|move-item|mv|clear-content|set-content|truncate|kill|stop-process|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?=[ \t(])|(?<![=\d])>{1,2}\s*[\w$"'\\]|\.unlink\(""")
calls={}
matched=0
with (rec/'commands.jsonl').open('x',encoding='utf8') as out:
    for i,line in enumerate(raw[2750:],2751):
        j=json.loads(line)
        p=j.get('payload',{})
        if j.get('type')!='response_item' or p.get('type') not in ('custom_tool_call','function_call'): continue
        body=p.get('input',p.get('arguments',''))
        calls[i]=body
        hits=[(x.start(),x.group()) for x in danger.finditer(body)]
        print(i,p['name'],'hits',hits)
        if hits: matched+=1
        for start,token in hits: print('context',repr(body[max(0,start-22):start+32]))
        print(json.dumps(dict(line=i,name=p['name'],body=body,hits=hits),ensure_ascii=False),file=out)
print('delta tool calls / matching calls',len(calls),matched)
for file in (q/'intake_q7.py', q/'records/ledger.txt', q/'records/freeze.txt', q/'records/gate.txt',tc/'AUX_NEXT_29Q7.md',tc/'CLAIMS_AUX_NEXT_29Q7.txt',
             tc/'AUX_LOCAL_GAPS_29P.md',tc/'CLAIMS_AUX_LOCAL_GAPS_29P.txt',tc/'SIGNED_AND_DISPATCH_SUPP04_29J.md',
             q.parents[4]/'HANDOFF_SKEW_29P.md',q.parents[4]/'CLAIMS_HANDOFF_SKEW_29P.txt',q.parents[5]/'HANDOFF_50II_29N.md',
             *(q.parents[6]/('HANDOFF_29J_B3_'+k+'.md') for k in ('CLOCK','REMAINDER','FIXED_R2'))):
    if file.is_file(): mark(file,'context','previous closeout or administrative inventory')
for p in (Path(__file__),rec/'commands.jsonl',t5/'cl958_reviewer_tools_v6/r3/gate_all.py'):
    mark(p,'tooling','v4 audit or prior gate')
with (rec/'premises.tsv').open('x',encoding='utf8') as f:
    print('role','statement/use','file','sha256','literal or alias',sep='\t',file=f)
    for p,(role,use) in items.items():
        ix=','.join(str(i) for i,v in calls.items() if p.name in v)
        print(role,use,p.relative_to(t5) if p.is_relative_to(t5) else p,sha(p),ix or 'bound by alias or source manifest',sep='\t',file=f)
    print('tooling','thread',session,hashlib.sha256(b'\n'.join(raw)).hexdigest(),'1-'+str(len(raw)),sep='\t',file=f)
print('1 authority, 2 original calls, 3 previous acceptance and inventory. No required software file absent.')
print('Scope: Codex tool call messages only, excluding OS internals and later audit readback. No data or site operation requested.')
print('RESULT: PASS')
