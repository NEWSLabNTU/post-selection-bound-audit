"""Assemble retained evidence and this chat's complete post-stage1 tool scan."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
REPORT=B/'REPORT_CL286_REVISION_09_CL540_STAGE2.md';SUMS=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE2.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='18ec3357a1fba0b98590072ee2e3840ff56811c0998654b4b4a82591a8218446'
stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
bodypath=C/'STAGE2_REPORT_BODY.txt';before={str(p):sha(p) for p in (Path(__file__),bodypath)}
save(R/'stage2_assembly.before.json',dict(at=stamp,scripts=before))
events=[];boundaries=[]
with LOG.open(encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        if assistant and BOUNDARY in json.dumps(p,ensure_ascii=False):boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):events.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
assert boundaries,'stage1 delivery boundary not found'
start,started=boundaries[-1];calls=[r for r in events if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    hits=sorted(set(m.group(0) for m in pattern.finditer(json.dumps(row['payload'],ensure_ascii=False))))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),boundary_report_sha256=BOUNDARY,boundary_line=start,boundary_timestamp=started,scan_at=stamp,last_included_line=calls[-1]['line'] if calls else start,total_calls=len(calls),matched_calls=len(matches),matches=matches)
save(R/'STAGE2_TOOL_SCAN.json',scan)
with (R/'STAGE2_ALL_TOOL_CALLS.jsonl').open('x',encoding='utf-8') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
scope=dict(at=stamp,stage1_report_sha256=BOUNDARY,records={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file()},scripts={p.name:sha(p) for p in sorted(C.glob('*.py'))},design=dict(path=str(B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md'),sha256=sha(B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md')),release_draft=dict(path=str(B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md'),sha256=sha(B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md')))
save(C/'EVIDENCE_STAGE2.json',scope)
paths=sorted(p for p in C.rglob('*') if p.is_file())
index='| Path | SHA-256 |\n|---|---|\n'+''.join('| ['+p.name+']('+p.as_posix()+') | `'+sha(p)+'` |\n' for p in paths)
summary='Scan source '+str(LOG)+'; after stage1 delivery at line '+str(start)+' through line '+str(scan['last_included_line'])+'. '+str(len(calls))+' tool calls; '+str(len(matches))+' lexical/script candidates. All calls retained in STAGE2_ALL_TOOL_CALLS.jsonl; matching original arguments reproduced below. This assembly invocation is included. Lexical candidates are not counts of destructive actions.'
raw='\n\n'.join('Log line '+str(row['line'])+'\n\n```json\n'+json.dumps(row,ensure_ascii=False,indent=2)+'\n```' for row in matches)
body=bodypath.read_text(encoding='utf-8')
for key,value in dict(STAMP=stamp,INDEX=index,SCAN_SUMMARY=summary,SCAN_RAW=raw).items():body=body.replace('{'+key+'}',value)
with REPORT.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
after={str(p):sha(p) for p in (Path(__file__),bodypath)};assert before==after
save(R/'stage2_assembly.after.json',dict(at=stamp,scripts=after,unchanged=before==after,report_sha256=sha(REPORT)))
allpaths=set(p for p in C.rglob('*') if p.is_file())|{REPORT,B/'DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md',B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md'}
with SUMS.open('x',encoding='utf-8',newline='\n') as f:
    for p in sorted(allpaths):f.write(sha(p)+'  '+p.as_posix()+'\n')
delivery={str(p):sha(p) for p in (REPORT,SUMS)};save(R/'STAGE2_DELIVERY.json',delivery);print(json.dumps(delivery,indent=2))
