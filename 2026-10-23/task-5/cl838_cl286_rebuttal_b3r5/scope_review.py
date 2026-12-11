"""Extract actual tool inputs in this review from this chat only, including nested commands."""
from pathlib import Path
import json
import re
p=Path.home()/'.codex/sessions/2026/12/01/rollout-2026-12-01T00-42-53-01a22d56-7ee3-70c3-a717-26d786fe1f63.jsonl'
start=None
count=0
print('transcript',p)
for i,line in enumerate(p.open(encoding='utf-8'),1):
    item=json.loads(line).get('payload',{})
    if not start and item.get('role')=='user' and 'New Review:' in str(item.get('content')) and 'DISPATCH_CODEX_REBUTTAL_AND_B3R5_CL835_r2.md' in str(item.get('content')):
        start=i
    if start and item.get('type') in ('custom_tool_call','function_call'):
        args=item.get('arguments',item.get('input',''))
        print(i,item.get('name'),args)
        print('lexical hits',re.findall(r'(?i)\b(?:rm|rmdir|remove-item|unlink|move-item|ssh|scp|sudo|start-process|git reset)\b',str(args)))
        count+=1
print('user record',start,'through',i,'outer calls',count,'including nested expressions. Scope covers this chat, not OS-level traces.')
assert start and count
