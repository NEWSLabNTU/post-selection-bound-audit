from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parent
before=json.loads((R/'records/STEP0.json').read_bytes())
rows=[]
for row in before['candidate_members']:
    p=Path(row['path']);got=hashlib.sha256(p.read_bytes()).hexdigest()
    rows.append(dict(path=str(p),before=row['observed'],after=got,match=got==row['observed']))
with (R/'records/CANDIDATE_AFTER.json').open('x',encoding='utf-8') as f:json.dump(dict(passed=all(r['match'] for r in rows),rows=rows),f,indent=2)
source=Path(r'C:\Users\12254\.codex\sessions\2026\11\24\rollout-2026-11-24T18-17-28-01a20be8-89b2-7193-bcf0-693a18d388ca_01a20d0f-7cae-7722-825b-57295984723b.jsonl')
events=[];started=False;start=None;end=0
with source.open(encoding='utf-8') as f:
    for n,line in enumerate(f,1):
        end=n
        obj=json.loads(line);payload=obj.get('payload',{})
        if not started and payload.get('type')=='message' and payload.get('role')=='user':
            text=str(payload.get('content',''))
            if 'new task' in text.lower() and 'SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md' in text:
                started=True;start=n
        if started and payload.get('type') in ('function_call','custom_tool_call'):
            events.append(dict(line=n,timestamp=obj.get('timestamp'),payload=payload))
out=dict(source=str(source),start_line=start,end_line=end,tool_calls=events,limitations=['Records tool calls, not every nested filesystem event; payload strings include script creation as well as invocations.','Agent scope recorded separately; no inference of completed remote execution from command strings in generated files.'])
with (R/'records/MAIN_TOOL_SCOPE.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(candidate_rows=len(rows),candidate_unchanged=all(r['match'] for r in rows),scope_start=start,scope_end=end,tool_calls=len(events))))
