"""Supplement 30G by matching native Codex function and custom calls.
trace_fg.txt covered the expanded commands, but yielded no supplemental native IDs.
This file covers the native calls only. Neither the previous output nor its criteria change.
"""
import hashlib,sys,json,re
from pathlib import Path
d=Path(__file__).resolve().parent
def h(b):return hashlib.sha256(b).hexdigest()
def ck(t,g,w):
    print(t,'observed=',g,'expected=',w)
    if g!=w:raise SystemExit(1)
def lock():
    ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
    ck('original output',h((d/'records/trace_fg.txt').read_bytes()),'97d8dafef4dc22c856a686d1058b0519cfba43c815657aa63e52c1ef14143e8d')
    ck('expanded commands',h((d/'records/events_fg.json').read_bytes()),'6ae0fe1c14dea54df47c687968816aee0e1fd7926d130fc01582e65d3cc4d9f3')
lock()
s=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('SOURCE',s)
seq=[]
verb=re.compile(r'(?im)(?:^|[\n;|])\s*(?:sudo|ssh|scp|rsync|rm|del|mv|move|cp|rmdir|taskkill|kill|bash|(?:start|stop)-process|(?:add|set|clear)-content|(?:move|remove|copy|new)-item|out-file|tee-object|invoke-command|git\s+push)(?=\s|$)')
with s.open(encoding='utf-8') as inp:
    for n,row in enumerate(inp,1):
        if n<47021 or 'call' not in row:continue
        o=json.loads(row)
        p=o.get('payload')
        if not isinstance(p,dict) or p.get('type') not in ('function_call','custom_tool_call'):continue
        a=p.get('input') or p.get('arguments','')
        if type(a)!=str:continue
        if 'FG-NATIVE-ID-SUPPLEMENT-END' in a: break
        if not seq and 'intake_30g.py' not in a and 'trace_30g.py' not in a and 'carry30g.py' not in a:continue
        seq.append((n,p['type'],p.get('name'),p.get('call_id'),h(a.encode())))
        print(*seq[-1])
        for m in verb.finditer(a):print('NATIVE REVIEW',n,repr(m[0]))
print('COUNT',len(seq))
print('COVERAGE',seq[0][0] if seq else None,seq[-1][0] if seq else None)
print('Bounded to this job, not terminal outputs. Expanded commands in calls_30g.json and events_fg.json, followed by the scan, SHA and final document commands listed in the delivery.')
lock()
