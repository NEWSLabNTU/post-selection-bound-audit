from pathlib import Path
import json,re
s=Path.home()/'.codex/sessions/2026/12/01/rollout-2026-12-01T00-42-53-01a22d56-7ee3-70c3-a717-26d786fe1f63.jsonl'
start=None
calls=0
print('source:',s)
for i,line in enumerate(s.open(encoding='utf-8'),1):
    a=json.loads(line).get('payload',{})
    if not start and a.get('role')=='user' and 'New Review:' in str(a.get('content')) and 'DISPATCH_CODEX_CONFIRM_REVIEW_REV11.md' in str(a.get('content')):
        start=i
    if start and a.get('type') in ('function_call','custom_tool_call'):
        args=a.get('arguments',a.get('input',''))
        calls+=1
        print(i,a.get('name'),args)
        print('lexical matches',re.findall(r'(?i)\b(?:ssh|scp|sudo|rm|unlink|remove-item|move-item|rmdir|start-process|git reset)\b',str(args)))
print('scope user record',start,'to',i,'outer calls',calls,'includes nested expressions. No OS-level trace.')
assert start and calls
