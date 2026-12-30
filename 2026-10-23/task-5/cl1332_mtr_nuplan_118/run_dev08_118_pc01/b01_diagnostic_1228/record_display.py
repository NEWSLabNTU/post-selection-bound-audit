"""Preserve this session's first failed JS display and its diagnostic. No rerun."""
from pathlib import Path
import json
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
which={}
with (W/'records/display_js01.jsonl').open('x',encoding='utf-8') as out,session.open('rb') as f:
    for i,raw in enumerate(f,1):
        if b'"response_item"' not in raw[:180] or not raw.endswith(b'\n'): continue
        x=json.loads(raw)
        p=x['payload']
        c=p.get('call_id')
        if not c:continue
        if p.get('type') in ('function_call','custom_tool_call'):
            s=str(p.get('input',p.get('arguments','')))
            if 'map(l=>l.slice(0,140)).slice(0,15)' in s and 'C2591).split' in s and 'slice(148,176)' in s and len(s)<1000:
                which[c]='original'
            elif s.startswith('let q=load("eq");let d=[q.C2591,load('):
                which[c]='diagnostic'
        if c in which:
            print(json.dumps([i,which[c],p],ensure_ascii=False),file=out)
            print(i,which[c],p['type'])
