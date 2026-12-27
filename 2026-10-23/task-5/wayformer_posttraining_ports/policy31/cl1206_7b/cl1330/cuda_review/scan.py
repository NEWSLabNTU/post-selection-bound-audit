"""CL1330 CUDA request token inventory. Own Codex tool requests only."""
import json,re,hashlib
from pathlib import Path
log=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
pat=r'(?<![.\w])(?:rm|del|mv|rmdir|remove-item|move-item|unlink|sudo|kill|pkill|reboot|shutdown|ssh|scp|rsync|apply_patch|write_text|write_bytes|rename|replace|mkdir|add|ret|send_message_to_thread)(?![.\w])'
with log.open('rb') as transcript,(Path(__file__).parent/'records/scan.txt').open('x',encoding='utf8') as out:
    start=None
    for n,line in enumerate(transcript,1):
        if not start:
            if n<8232 or not ('趁 241 空卡'.encode() in line or b'WF241 immediate.' in line):continue
            start=n
        a=json.loads(line);v=a.get('payload',{})
        if a.get('type')!='response_item' or v.get('type') not in ('custom_tool_call','function_call'):continue
        s=v.get('input',v.get('arguments',''))
        print(n,v.get('name'),hashlib.sha256(s.encode()).hexdigest()[:12],re.findall(pat,s,re.I),file=out)
    print(log,start,n,'no variable expansion or subsequent delivery',file=out)
