"""Codex subagent self-record. Do not copy source bodies, inherited history or tool results."""
import hashlib,json,re,sys
from pathlib import Path
log=Path('C:/Users/12254/.codex/sessions/2026/12/29/rollout-2026-12-29T12-26-05-01a2c00c-5c2a-7451-bc1a-3e131b20086f.jsonl')
start=False
count=0
hits=0
print('origin',log)
pat=re.compile(r'(?i)(?:^|[;|&\n]\s*|\x60)(?:rm|del|mv|rmdir|remove-item|move-item|git\s+(?:reset|clean)|taskkill|stop-process|ssh|scp|curl|invoke-expression|start-process)(?:\s|$)')
for n,line in enumerate(log.open(encoding='utf-8'),1):
    item=json.loads(line)
    payload=item.get('payload',{})
    if item['type']!='response_item' or payload.get('type')!='custom_tool_call' or payload.get('name')!='exec':
        continue
    raw=payload['input']
    if raw.startswith('store("r",'):
        start=True
    if not start:
        continue
    count+=1
    typ='read / command'
    if 'await eval(load("add"))' in raw or raw.startswith('text(await tools.apply_patch('):
        typ='local new file or draft edit'
        cmd=raw.split('\n')[0][:140]
    else:
        cmd=raw
    h=hashlib.sha256(raw.encode()).hexdigest()
    found=pat.findall(cmd)
    hits+=len(found)
    print(n,payload['call_id'],h,typ,'risk-pattern',found,cmd)
print('recorded exec expressions',count,'risk-pattern matches',hits)
print('Scope: own Codex exec inputs up to this read. Commands retain the shared JS prefix extension via load("p").')
print('No expansion of software source, patches, imports or nested Python. New files, read-only consumers, redirects, later gate and delivery are accounted for in the handoff.')