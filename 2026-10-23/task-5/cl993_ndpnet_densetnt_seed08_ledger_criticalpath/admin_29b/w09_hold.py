"""Evidence for the W09 local non-issue. Reads only two new observations. No live I/O."""
import hashlib
from pathlib import Path
import re

rec=Path(__file__).resolve().parent/'records'
def check(label,got,want):
    print(label,'observed='+str(got),'expected='+str(want),flush=True)
    if got!=want:
        raise AssertionError(label)


def capture(name,pin):
    b=(rec/name).read_bytes()
    check(name,hashlib.sha256(b).hexdigest(),pin)
    return b.decode('utf8').splitlines()


ops=capture('w09_local_calls.txt','e9bdbb9e590f622b29a2149f9459c9e99cab11ca3770e074c83d98c0418b834d')
acl=capture('w09_parent_observation.txt','9de0ce3080802b0926cf502e6d93a6db204d091b91a05053e0ac4b232c7b5caa')
print('Codex W09. Scope four local preflight commands and original common definitions.')
check('steps',[x.split(' ',1)[0] for x in ops],['common','1','2','3','4'])
danger=r'(?:^|[\s;{}|&])(?:del|rm|mv|rmdir|move|erase|remove-item|move-item|set-acl|icacls|set-content|clear-content|copy-item|stop-process|taskkill|kill|ssh|scp|sftp|invoke-webrequest|invoke-restmethod|python|bash)(?=\s|$)'
check('network writer removal launcher',[x for x in (re.findall(danger,line,re.I) for line in ops) if x],[])
check('parent-only descriptor command','Get-Acl -LiteralPath $n' in ops[3] and 'Get-ChildItem' not in ops[3],True)
check('parent directory present',acl[0],'directory True')
for pos,label in ((6,'authenticated'),(8,'users')):
    fields=acl[pos].split()
    grant=(fields[0],fields[2],'ObjectInherit' in fields,bool(int(fields[1]) & 0x80000000))
    check('observed generic read ACE',grant,(label,'Allow',True,True))
print('Original order requires account isolation. Inherited broad read applies to new children.')
print('Disposition HOLD_BEFORE_CREATION. No site or wrapper call in captured scope.')
print('No check of existing log body, no retest or evidence on either remote target.')
print('Manual tail: local time, captures, static analysis of originals, write-once administrative note, gate and readback.')
print('Inventory, premise for order: W09 order + receipt, general 29B order + receipt, v4, 29B handoff + receipt, independent review.')
print('Inventory, premise for containment: original n0_118.py, first masked descriptor. Fixed request pinned but unused.')
print('Inventory, tools: release 07, call ledger, this scanner, its plan and pre/post, gate and receipt. No old SSH record.')
