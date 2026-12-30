"""Read only the existing local HOLD and PC command evidence. No log-root listing or live access."""
from pathlib import Path
import re,hashlib,json
from datetime import datetime
d=Path(__file__).resolve().parent
r=d/'records'
def note(*v):print(*v,file=o,flush=True)
def fetch(p,h):
    b=p.read_bytes()
    actual=hashlib.sha256(b).hexdigest()
    note(p.name,'expected',h,'observed',actual)
    if h!=actual:raise SystemExit(2)
    return b.decode()
with (r/'evidence34.txt').open('x',encoding='utf8',newline='\n') as o:
    cmd=fetch(r/'log34.tsv','fe12f7077a75548027693d58a47ab843fbc431fd251c824892a5c5a08a1a04e1')
    src=fetch(d/'identity_live.py','5e3d03c1cb6361bb675eacd41f589eef570d9e28af7ee514e26c091e0b25e666')
    result=fetch(r/'identity_live.txt','d230bb1f3171155262db0e5af52519dee28726be88a404df120f6e2bca8a9659')
    claim=fetch(r/'identity_claim.json','81662ac88071d794ae56fd9894707ced6647523ae7ead8048f64f468ec23e2f4')
    note('claim time',json.loads(claim)['at'])
    note('first and last output lines',result.splitlines()[0],result.splitlines()[-1])
    note('last write',datetime.fromtimestamp((r/'identity_live.txt').stat().st_mtime).astimezone().isoformat())
    note('slot recorded', (r/'identity_slot.json').exists())
    for i,x in enumerate(src.splitlines(),1):
        if 66<=i<=85:note('identity_live.py',i,x)
    pattern=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|systemctl|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message)(?=\s|\(|$)')
    for name,b in [('commands',cmd),('identity_live.py',src)]:
        hits=[(j,m.group()) for j,x in enumerate(b.splitlines(),1) for m in pattern.finditer(x)]
        note('destructive command scan',name,'expected no operations; observed token matches',hits)
        for j,x in enumerate(b.splitlines(),1):
            if re.search(r'exec\(|subprocess\.run\(|\.open\(|\.iterdir\(|\.mkdir\(',x):
                note('manual inspection',name,j,x[:180])
    for x in cmd.splitlines():
        if x.startswith('87\t'):note('PC invocation',x)
    note('HOLD. No slot directory queried. No attempt to infer or recalculate a number.')
