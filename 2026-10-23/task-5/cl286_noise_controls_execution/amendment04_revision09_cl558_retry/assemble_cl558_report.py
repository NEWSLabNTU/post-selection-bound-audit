"""Assemble saved observations, manual source analysis and complete own tool scan.

No remote command, no rerun or modification of failed test/report helper.
"""
from pathlib import Path
import datetime,hashlib,json,re
from report_body_data import BODY
C=Path(__file__).resolve().parent;B=C.parent;R=C/'records'
REPORT=B/'REPORT_CL286_CL558_P2_RETRY_AND_REMAINING_CHECKS.md'
SUMS=B/'SHA256SUMS_CL286_CL558_P2_RETRY_AND_REMAINING_CHECKS.txt'
LOG=Path(r'C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl')
BOUNDARY='5f4d762767caa6040305761a7c4a4b795729ffdede5f75db074f22db71926409'
TZ=datetime.timezone(datetime.timedelta(hours=8));stamp=datetime.datetime.now(TZ).isoformat()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):
    with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(v,f,ensure_ascii=False,indent=2);f.write('\n')
before={str(p):sha(p) for p in (Path(__file__),C/'report_body_data.py')}
save(R/'assembly.before.json',dict(at=stamp,scripts=before))
final=load(R/'FINAL_LOCAL_EVIDENCE.json');p2=load(R/'P2_R1_RESULT.json');p3=load(R/'P3_RESULT.json')
p5lines=[x[len('CL540_P5 '):] for x in (R/'p5_raw.stdout.txt').read_text(encoding='utf-8').splitlines() if x.startswith('CL540_P5 ')]
p5=json.loads(p5lines[0]);p6=load(R/'p6_raw.stdout.txt')
p7err=(R/'p7_raw.stderr.txt').read_text(encoding='utf-8');helpererr=(R/'p14_scale.supervisor.stderr.txt').read_text(encoding='utf-8')
counts=[];table=['| Source / kind | Selected source lines | Count | Threshold | Margins from saved output |','|---|---|---:|---|---|']
for entry in p6['description']:
    for kind in ('boundary','switching'):
        for row in entry[kind]['counts']:
            counts.append(dict(source=entry['seed'],kind=kind,path=entry[kind]['path'],**row))
            table.append('| '+entry['seed']+' / '+kind+' | '+str(row['line'])+' | '+str(row['n'])+' | '+row['threshold']+' | n-4='+str(row['margin_to_4'])+' |')
for entry in p6['cross']:
    for kind in ('rho_D','transfer'):
        grouped={}
        for row in entry[kind]['counts']:
            counts.append(dict(source=entry['pair'],kind=kind,path=entry[kind]['path'],**row))
            key=(row['direction'],row['n'],row['threshold'],row['margin_above_6'],row['margin_below_2455'])
            grouped.setdefault(key,[]).append(row['line'])
        for (direction,n,limit,above,below),line_numbers in grouped.items():
            table.append('| '+entry['pair']+' / '+kind+' / '+str(direction)+' | '+','.join(map(str,line_numbers))+' | '+str(n)+' | '+limit+' | n-6='+str(above)+'; 2455-n='+str(below)+' |')
events=list(final['events'])
for filename,label in [('inventory.supervisor.after.json','initial network check'),('inventory_vpn.supervisor.after.json','VPN continuation check'),('p14_scale.supervisor.after.json','P14 report helper error')]:
    entry=load(R/filename);events.append(dict(at=datetime.datetime.fromtimestamp(entry['at'],TZ).isoformat(),phase='returned',step=label,rc=entry['rc']))
entry=load(R/'dispatcher_stop.after.json');events.append(dict(at=entry['at'],phase='no matching dispatcher; no signals',step='local dispatcher inventory',rc=0))
events.sort(key=lambda r:r['at'])
timeline='| Time UTC+08 | Step | Event | rc |\n|---|---|---|---:|\n'+''.join('| '+r['at']+' | '+r['step']+' | '+r['phase']+' | '+str(r.get('rc',''))+' |\n' for r in events)
summary=dict(at=stamp,p2=p2,p3=p3,p5=dict(passed=p5['passed'],checks=p5['checks'],spawns=p5['spawns'],production_stage_status=p5['production_stage_status'],stop_report=p5['stop_report'],stop_sha256=p5['stop_sha256']),p6_count_rows=counts,p7=dict(passed=False,raw_stderr=str(R/'p7_raw.stderr.txt'),raw_stderr_sha256=sha(R/'p7_raw.stderr.txt')),report_helper=dict(rerun=False,raw_stderr=str(R/'p14_scale.supervisor.stderr.txt'),raw_stderr_sha256=sha(R/'p14_scale.supervisor.stderr.txt')),events=events,discipline_issue='Automatic sequence continued after independent report helper failed; explicitly submitted for review, no claim of retrospective authorization.')
save(R/'DELIVERY_SUMMARY.json',summary)
calls=[];boundaries=[]
with LOG.open(encoding='utf-8') as f:
    for number,line in enumerate(f,1):
        row=json.loads(line);p=row.get('payload',{})
        assistant=(p.get('type')=='message' and p.get('role')=='assistant') or p.get('type')=='agent_message'
        msg=p.get('message') or ''.join(c.get('text','') for c in p.get('content',[]) if isinstance(c,dict))
        if assistant and BOUNDARY in msg and msg.strip().startswith('\u5df2\u4fdd\u5b58\uff1a'):
            boundaries.append((number,row.get('timestamp')))
        if p.get('type') in ('function_call','custom_tool_call'):
            calls.append(dict(line=number,timestamp=row.get('timestamp'),payload=p))
assert boundaries,'prior delivery boundary not found'
start,started=boundaries[-1];calls=[r for r in calls if r['line']>start]
pattern=re.compile(r'\b(?:rm|rmdir|mv|kill|taskkill|Stop-Process|Remove-Item|Move-Item|Set-Content|Out-File)\b|unlink|os\.(?:rename|replace|_exit)|write_(?:text|bytes)|apply_patch|open\([^\n]{0,180}[\x22\x27][wax][bt]?|exec_command|\.py\b',re.I)
matches=[]
for row in calls:
    hits=sorted(set(m.group(0) for m in pattern.finditer(json.dumps(row['payload'],ensure_ascii=False))))
    if hits:matches.append(dict(**row,matched_tokens=hits))
scan=dict(source=str(LOG),boundary_report_sha256=BOUNDARY,boundary_line=start,boundary_timestamp=started,scan_at=stamp,last_included_line=calls[-1]['line'] if calls else start,total_calls=len(calls),matched_calls=len(matches),matches=matches)
save(R/'TOOL_SCAN_CL558.json',scan)
with (R/'ALL_TOOL_CALLS_CL558.jsonl').open('x',encoding='utf-8',newline='\n') as f:
    for row in calls:f.write(json.dumps(row,ensure_ascii=False)+'\n')
scope=dict(at=stamp,source=str(C),records={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file()},scripts={p.name:sha(p) for p in sorted(C.iterdir()) if p.is_file()},local_fixture_roots=[str(B/'p2c558_01'),str(B/'p3c540_01')],remote_fixture_roots=['/home/thsxw/cl131/cl286_noise_controls_execution/'+n for n in ['cl558_p2_01','cl540_p3_01','cl540_p5_01','cl540_p7_01']])
save(C/'EVIDENCE_CL558.json',scope)
paths=sorted(p for p in C.rglob('*') if p.is_file())
index='| Path | SHA-256 |\n|---|---|\n'+''.join('| ['+p.name+']('+p.as_posix()+') | `'+sha(p)+'` |\n' for p in paths)
scantext='Own session log: '+str(LOG)+'. Boundary: previous final delivery at line '+str(start)+' ('+str(started)+'); through line '+str(scan['last_included_line'])+' including this assembly invocation. Total tool calls: '+str(len(calls))+'. Lexical/script candidates: '+str(len(matches))+'. All calls are retained in ALL_TOOL_CALLS_CL558.jsonl; matched original arguments follow. These are textual candidates, not counts of destructive operations.'
raw='\n\n'.join('Log line '+str(r['line'])+'\n\n```json\n'+json.dumps(r,ensure_ascii=False,indent=2)+'\n```' for r in matches)
values=dict(STAMP=stamp,C=C.as_posix(),R=R.as_posix(),B=B.as_posix(),P6_TABLE='\n'.join(table),P7_ERROR='```text\n'+p7err+'\n```',P14_ERROR='```text\n'+helpererr+'\n```',TIMELINE=timeline,SCAN_SUMMARY=scantext,INDEX=index,SCAN_RAW=raw)
body=re.sub(r'\{\{([A-Z0-9_]+)\}\}',lambda m:values[m.group(1)],BODY)
with REPORT.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
after={p:sha(Path(p)) for p in before}
save(R/'assembly.after.json',dict(at=datetime.datetime.now(TZ).isoformat(),scripts=after,unchanged=before==after,report_sha256=sha(REPORT)))
assert before==after
manifest=set(p for p in C.rglob('*') if p.is_file())|{REPORT}
for root in (B/'p2c558_01',B/'p3c540_01'):
    manifest.update(p for p in root.rglob('*') if p.is_file())
with SUMS.open('x',encoding='utf-8',newline='\n') as f:
    for p in sorted(manifest):f.write(sha(p)+'  '+p.as_posix()+'\n')
delivery=dict(report=dict(path=str(REPORT),sha256=sha(REPORT)),manifest=dict(path=str(SUMS),sha256=sha(SUMS),files=len(manifest)),scan=dict(calls=len(calls),matched=len(matches),boundary_line=start),status='P2/P3/P5 checks returned success; P6 counts retained; P7 stopped; discipline issue requires review')
save(R/'DELIVERY_CL558.json',delivery)
print(json.dumps(delivery,ensure_ascii=True,indent=2))
