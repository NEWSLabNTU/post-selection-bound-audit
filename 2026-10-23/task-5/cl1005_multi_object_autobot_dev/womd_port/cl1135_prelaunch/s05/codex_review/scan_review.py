"""Codex session input inventory. Read just tool calls, never messages, model reasoning or output bodies."""
from pathlib import Path
import hashlib,json,re,sys
path=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T11-45-03-01a272a7-69ef-7ca0-9c59-7ba8f4f3f4f5.jsonl'
print('source',path.name,'tool',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
data=path.read_bytes()
print('prefix bytes',len(data),'prefix sha256',hashlib.sha256(data).hexdigest())
rx=re.compile(r'(?i)(?<![\w.])(?:remove-item|move-item|clear-content|clear-item|stop-process|restart-computer|format-volume|invoke-command|start-process|invoke-expression|ssh|scp|sftp|rsync|sudo|kill|pkill|rm|rmdir|del|erase|unlink|git\s+(?:push|reset|clean)|curl|wget|bash|wsl)(?=\s|$)')
names=re.compile(r'(?i)(?<![-\w.])[-\w.]+\.(?:py|sh|md|txt|jsonl?|tar|log|csv)\b')
writers=re.compile(r'(?i)(?:New-Item|Set-Content|Add-Content|Out-File|apply_patch|load\([\'"]add[\'"]\))')
hits=[]
seen=set()
n=0
unread=[]
for i,row in enumerate(data.splitlines(),1):
    try:
        item=json.loads(row)
    except ValueError:
        unread.append(i)
        continue
    if item.get('type')!='response_item':
        continue
    p=item.get('payload') or {}
    if p.get('type') not in ('custom_tool_call','function_call','local_shell_call'):
        continue
    cmd=p.get('input',p.get('arguments',p.get('action','')))
    if not isinstance(cmd,str):
        cmd=json.dumps(cmd)
    n+=1
    found=sorted(set(names.findall(cmd)))
    print(i,p.get('name',p.get('type')),'writes='+','.join(sorted(set(writers.findall(cmd)))),'file tokens='+','.join(found))
    seen.update(found)
    for m in rx.finditer(cmd):
        hits.append((i,m.group(0)))
print('calls',n,'unparsed line numbers',unread)
print('destructive/remote/interpreter keyword candidates | expected no executed destructive/remote/target command | raw candidates',hits)
print('manual scope: distinguish embedded text and read-only references from execution, expand aliases and scripted dependencies in report')
print('distinct tokens',len(seen))
print(' '.join(sorted(seen)))
