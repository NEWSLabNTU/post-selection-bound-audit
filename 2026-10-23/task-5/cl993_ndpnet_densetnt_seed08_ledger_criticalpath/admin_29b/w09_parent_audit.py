"""Offline administrative receipt for the second local stop. No active check."""
from pathlib import Path
import re
import hashlib

root = Path(__file__).resolve().parent

def check(label, actual, expected):
    print(label, 'observed='+str(actual), 'expected='+str(expected), flush=True)
    if actual != expected:
        raise AssertionError(label)

def checked_text(filename, pin):
    data=(root / filename).read_bytes()
    check('input identical '+filename, hashlib.sha256(data).hexdigest()==pin, True)
    return data.decode('utf8')

commands = checked_text('records/w09_parent_calls.txt','f161360f303b24035558505d2aed87ec10332e365c894c787f0773d740f6f214')
script = checked_text('w09_parent_only.ps1','7749e30f556e7c6ae68e551d073781e28f4e61916fd3d7a29a41abd892a10c36')
check('call coverage', [x.split(' ',1)[0] for x in commands.splitlines()], ['common','write','1','2','3','4','5','6'])
unsafe = r'(?:^|[\s;{}|&])(?:del|rm|mv|rmdir|move|erase|remove-item|move-item|set-acl|icacls|set-content|clear-content|copy-item|stop-process|taskkill|kill|ssh|scp|sftp|invoke-webrequest|invoke-restmethod|python|bash|start-process|Get-ChildItem|mkdir|new-item)(?=\s|$)'
check('network, launch, enumeration or mutation verbs',len(re.findall(unsafe,commands+'\n'+script,re.I)),0)
check('inspection file methods',sorted(set(re.findall(r'\[IO\.(?:File|Directory)\]::(\w+)',script))),['GetAttributes','GetParent'])
check('exclusive creation limited to local evidence','[IO.FileMode]::CreateNew' in commands,True)
check('only parent metadata script invoked',commands.count("& (Join-Path $s 'w09_parent_only.ps1')"),1)
observations=(root/'records'/'w09_parent_only.post').read_text(encoding='utf8').splitlines()
check('retained observations only',observations[:6],["Taipei 2026-12-29 00:35:31 +08:00","fixed parents observed=plain expected=plain","old unused observed=True expected=True","new unused observed=True expected=True","parent replacement protection observed=False expected=True","HOLD_PARENT_REPLACEMENT"])
check('shell status',observations[6],'engine observed=True expected=True')
check('preflight post-checks',sum(1 for x in observations[7:] if x.startswith('post ') and x.split(' observed=')[-1].split(' expected=')[0]==x.split(' expected=')[-1]),3)
print('HOLD_PARENT_REPLACEMENT retained. Audit success is not site acceptance.')
print('Scope: six local commands and parent inspection only. No live access, no repeated metadata check.')
print('Tail: immutable local receipt, scanner and its pre/post, claim gate and readback are administrative only.')
