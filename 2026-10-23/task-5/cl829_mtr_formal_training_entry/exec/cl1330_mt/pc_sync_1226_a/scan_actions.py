"""Scope: manually transcribed action names from this Codex task turn only, not a raw-session parser."""
import hashlib,sys,re
from pathlib import Path
here=Path(__file__).resolve().parent
src=Path(__file__).read_bytes()
sha=hashlib.sha256(src).hexdigest()
with (here/'records'/'actions.txt').open('x',encoding='utf8') as out:
    print('source: current Codex turn visible tool record; manual action names + saved local script',file=out)
    print('self expected',sys.argv[1],'observed',sha,file=out)
    if sha!=sys.argv[1]:raise SystemExit(2)
    s=(here/'pc_readiness.py').read_bytes()
    expected='2dc3561b9125ef04ba05fc49456e3ec80e57e16b5ce05af885eefbb6c8019394'
    actual=hashlib.sha256(s).hexdigest()
    print('pc_readiness.py expected',expected,'observed',actual,file=out)
    if actual!=expected:raise SystemExit(2)
    actions=['load dec26 (stored string displayed only)','apply_patch Add pc_readiness.py','Get-FileHash pc_readiness.py','python -IB pc_readiness.py','Get-Content records/pc_readiness.txt','Get-FileHash pc_readiness.py records/pc_readiness.txt','Get-Content records/pc_readiness.txt','apply_patch Add scan_actions.py','Get-FileHash scan_actions.py','python -IB scan_actions.py','Get-Content records/actions.txt','Get-FileHash scan_actions.py']
    print('actions',*actions,sep='\n',file=out)
    pattern=r'(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|rsync|kill|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|replace)\b|git\s+(?:push|reset|clean)|\.open\([\'"](?:w|a))'
    hits=re.findall(pattern,'\n'.join(actions)+'\n'+s.decode()+'\n'+src.decode().split('    pattern=')[0].replace("r'(?i)",''))
    print('destructive/remote pattern matches expected [] observed',hits,file=out)
    print('writes: two new scripts, new records directory, two exclusive-create records. No raw transcript or external files scanned. Final display/hash calls listed prospectively.',file=out)
    if hits:raise SystemExit(2)
