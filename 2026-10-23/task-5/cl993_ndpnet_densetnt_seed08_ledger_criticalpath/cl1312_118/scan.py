"""Administrative inventory only. Never echo session contents, credentials, or source text."""
from pathlib import Path
import re,json,hashlib
p=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T20-16-31-01a2747b-aabd-7103-94aa-b78314d8e14e.jsonl'
start='2026-12-16T13:52:00'
out=[]
with p.open('rb') as fp:
    end=p.stat().st_size
    i=0
    while fp.tell()<end:
        line=fp.readline()
        i+=1
        x=json.loads(line)
        if x['timestamp'][:19]<start:continue
        d=x.get('payload') or {}
        if d.get('type') not in ('function_call','custom_tool_call'):continue
        body=d.get('input') or d.get('arguments') or ''
        hits=re.findall(r'(?i)(?<![\w-])(?:remove-item|move-item|rm|rmdir|del|unlink|shutil\.rmtree|kill|pkill|chmod|sudo|scp|rsync|ssh|send_message_to_thread|run cl1312_state01)(?![\w-])',body)
        out.append((i,x['timestamp'],d.get('name',''),hashlib.sha256(body.encode()).hexdigest(),hits))
print('Source',p.name,'UTC from',start,'through line',i,'bytes',end,'tool inputs only',len(out))
for row in out:print(*row)
print('Lexical signal only. Includes quoted source and scanner expressions. Host internals, helper expansion, tool output, later calls and approval state are outside this scan.')
