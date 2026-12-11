"""Local report assembly and complete own-session tool scan. No remote operations."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
REPORT=B/'REPORT_CL286_CL564_N_PACKAGE_FOR_REVIEW.md';SUMS=B/'SHA256SUMS_CL286_CL564_N_PACKAGE.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl');BOUNDARY='5a471b943c28a8690d36b53e94c6b444761e7f68e740a30b9ab1f8a14e6825e0'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_bytes())
def write(p,s):
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(s)
def save(p,v):write(p,json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def link(p):return '['+p.name+']('+p.as_posix()+')'
def block(v):return '```json\n'+json.dumps(v,ensure_ascii=False,indent=2)+'\n```'
before={str(p):sha(p) for p in (Path(__file__),C/'report_body.md')};save(R/'assembly.before.json',dict(at=stamp,scripts=before))
result=load(R/'BUILD_RESULT.json');assert result['passed']
compiled=load(R/'STATIC_COMPILE.json')
for row in compiled['files']:
    actual=sha(row['path']);print(json.dumps(dict(path=row['path'],observed=actual,expected=row['sha256'])));assert actual==row['sha256']
formal=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';expected='017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416';assert sha(formal)==expected
save(R/'FINAL_IDENTITY.json',dict(compiled_files_unchanged=len(compiled['files']),formal_log_sha256=sha(formal),approval_files=[str(p) for p in C.rglob('*APPROVAL*')],server_connections=0))
calls=[];bounds=[]
with LOG.open(encoding='utf-8') as f:
    for i,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{});assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):bounds.append((i,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):calls.append(dict(line=i,timestamp=row.get('timestamp'),payload=p))
assert bounds
start,started=bounds[-1];calls=[r for r in calls if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|exec_command|\.py\b',re.I)
matches=[r for r in calls if pattern.search(json.dumps(r['payload'],ensure_ascii=False))]
save(R/'TOOL_SCAN_CL564.json',dict(source=str(LOG),boundary_line=start,boundary_sha256=BOUNDARY,last_line=calls[-1]['line'],total_calls=len(calls),matched=len(matches),matches=matches,subagents_used=False))
write(R/'ALL_TOOL_CALLS_CL564.jsonl',''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in calls))
changes='| File | Old SHA-256 | New SHA-256 | Diff / reason |\n|---|---|---|---|\n'
for r in load(R/'SOURCE_CHANGES.json'):changes+='| '+link(Path(r['new']))+' | `'+r['old_sha256']+'` | `'+r['new_sha256']+'` | '+link(Path(r['diff']))+'; '+r['reason']+' |\n'
files=sorted(p for p in C.rglob('*') if p.is_file());index='| Path | SHA-256 |\n|---|---|\n'+''.join('| '+link(p)+' | `'+sha(p)+'` |\n' for p in files)
values=dict(STAMP=stamp,BUILD=block({k:v for k,v in result.items() if k!='plan'}),PLAN_LINK=link(C/'PLAN.json'),CHANGES=changes,EXPECTATIONS=block(load(C/'n_payload/RAW_EXPECTATIONS.json')),SCAN='Own session '+str(LOG)+', boundary line '+str(start)+' ('+str(started)+') through '+str(calls[-1]['line'])+' including this assembly invocation. All '+str(len(calls))+' calls retained; '+str(len(matches))+' lexical/script matches reproduced; no sampling, zero subagents.',INDEX=index,RAW='\n\n'.join('Log line '+str(r['line'])+'\n\n'+block(r) for r in matches))
body=re.sub(r'\{\{([A-Z_]+)\}\}',lambda m:values[m.group(1)],(C/'report_body.md').read_text(encoding='utf-8'));write(REPORT,body)
after={p:sha(p) for p in before};assert before==after;save(R/'assembly.after.json',dict(scripts=after,unchanged=True,report_sha256=sha(REPORT)))
paths=sorted(set(p for p in C.rglob('*') if p.is_file())|{REPORT});write(SUMS,''.join(sha(p)+'  '+p.as_posix()+'\n' for p in paths))
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(paths)),status='N package for review; no upload/preparation/run; no approval file');save(R/'DELIVERY_CL564.json',delivery);print('DELIVERY '+json.dumps(delivery,ensure_ascii=True))
