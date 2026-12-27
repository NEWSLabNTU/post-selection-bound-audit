"""Codex log inventory of this request's tool calls; no conversational content or tool outputs exported."""
import re,json,hashlib
from pathlib import Path
o=Path(__file__).resolve().parent
s=Path(r'C:\Users\12254\.codex\sessions\2026\12\13\rollout-2026-12-13T23-50-01-01a27018-c4a0-7123-866e-a9fe73f0e22c.jsonl')
h=lambda b:hashlib.sha256(b).hexdigest()
m='3213c382cc52c624d48bcd72bbde814abe067f48da299cd81fa54376a859e441'
risk=re.compile(r'(?i)(?<![\w.-])(?:rm|rmdir|del|erase|mv|unlink|remove-item|move-item|clear-content|set-content|stop-process|kill|sudo|ssh|scp|rsync|git\s+(?:push|reset|clean|restore)|shutil\.rmtree|os\.(?:remove|unlink|replace|rename)|-force)(?![\w.-])|(?<![=>])>(?!=|\s*\d)')
rows=s.read_bytes().splitlines()
start=None
calls=[]
for n,b in enumerate(rows,1):
    try: j=json.loads(b)
    except ValueError: continue
    p=j.get('payload') or {}
    if j.get('type')=='response_item' and p.get('role')=='user' and m in str(p.get('content')) and start is None: start=n
    if j.get('type')!='response_item' or p.get('type') not in ('function_call','custom_tool_call'): continue
    src=str(p.get('input',p.get('arguments','')))
    if start is None and ("store('d2'" in src or 'store("d2"' in src or (m in src and 'Get-FileHash' in src)): start=n
    if start: calls.append((n,str(p.get('name')),src))
with (o/'records/scan.txt').open('x',encoding='utf-8') as f:
    def log(*x): print(*x,file=f)
    log('checker',h(Path(__file__).read_bytes()))
    log('source',s.name,'start',start,'through',len(rows),'expected current request found','observed',bool(start),'calls',len(calls))
    log('line | tool | lexical candidates including JS, strings and patch literals | file tokens or refs (review manually)')
    for n,name,x in calls:
        names=re.findall(r'\bC\d{2}\b|[\w.-]+\.(?:py|md|txt|sh|jsonl?|log)\b|(?<!\w)\$(?:s|p|q|o|r|v|d|t)\b',x,re.I)
        log(n,name,sorted(set(risk.findall(x))),list(dict.fromkeys(names))[:35])
    log('Expected no destructive or remote command. Raw lexical hits above need classification. No shell expansion, subprocess tracing or future calls.')
    log('Inventory from the identified local inputs of the two recorded scripts. Roles and scope in report. Report tooling and later calls require manual supplement.')
    for src in [o.parent/'REVIEW_REQUEST_CL1158_MULTIOBJ_WOMD_WALK_R2_AND_LAUNCHER.md',o/'records/sources.txt']:
        for line in src.read_text(encoding='utf-8').splitlines():
            if re.match(r'^C\d+ \| sha \| ',line): log(line.split(' | ')[0],line.split(' | ')[2])
    for p in [o/'records/sources.txt',o/'scan.py',o.parents[1]/'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/s01/fetched_s02/ev/AFTER.txt',o.parents[1]/'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/s01/fetched_s02/ev/FILES.txt']:
        log('file',p.relative_to(o.parents[1]),h(p.read_bytes()))
