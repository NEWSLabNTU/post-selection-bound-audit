from pathlib import Path
import json,re
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
# Task: local own thread, only incoming administrative role or receipt references, not document contents.
n=m=0
seen=set()
for j,b in enumerate(source.open("rb"),1):
    if j>=26021:break
    if b'NDP' not in b.upper(): continue
    o=json.loads(b);p=o.get('payload',{})
    if not isinstance(p,dict):continue
    if p.get('role') not in ('user','developer','assistant') and p.get('type') not in ('user_message','agent_message','message'):continue
    a=p.get("message") or p.get("content") or p.get("text","")
    if isinstance(a,list):a='\n'.join(t.get('text','') for t in a if isinstance(t,dict))
    if not isinstance(a,str):continue
    if not re.search(r'\bNDP(?:Net)?|NDPNet',a,re.I) or len(a)>36000 or 'MEMORY_SUMMARY' in a:continue
    n+=1
    for t in re.split(r'[。；\n]|</?input>',a):
        if not re.search(r'NDP',t,re.I) or not re.search(r'签收|出具|保管|移交|接收|转交|核收|首读岗|T1|交接',t):continue
        if re.search(r'\\|/|\.tsv|[0-9a-f]{10}|mm|毫米|读数为|[,±]|\[\s*\-?\d+\.\d|判正|增益|S减',t): continue
        # Only display allowlisted roles, custody words and receipt numbers from the administrative exchange.
        x=re.findall(r'NDPNet|NDP|行政登记|原出具岗|独立签收|签收人|执行岗|原岗|原保管岗|原出具人|科研[（(]\d+[）)]|保管(?:岗|人|端)|移交(?:编号|号)?|首读岗|T1|已转交|转交|独立出具|接收|核收|已交|交接|实取|未证|未齐|未见|暂无|未确认|未核|回执|交付|正式|负责人|统筹|#[0-9]{4,6}|CL[0-9]{3,5}',t,re.I)
        sig=' '.join(x)
        if sig in seen or len(x)<2:continue
        seen.add(sig);m+=1;print(j,sig)
print('local message records with NDP',n,'distinct allowed cues',m,'expected source this thread only, stops before prior study')