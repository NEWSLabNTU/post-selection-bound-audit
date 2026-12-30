"""Only the issued PC dispatch, its receipt and the 24 explicit local bindings."""
import hashlib, json, re, sys, traceback
from pathlib import Path
from datetime import datetime
from contextlib import redirect_stdout, redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(k,actual,expected):
    print(k,'observed',actual,'expected',expected,flush=True)
    if actual!=expected or type(actual)!=type(expected):
        raise ValueError(k)
def get(rel,expected):
    b=(T/rel).read_bytes()
    check(rel,sha(b),expected)
    return b
def receipt(key,b,s):
    a=b.decode('utf-8-sig').splitlines()
    check(key+' last',a[-1],'RESULT: PASS')
    check(key+' filled',a[1],'draft sha256 after fill: '+s)
def main():
    print('PC local',datetime.now().astimezone().isoformat())
    r=get('cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt','86f99aa36133653c8189300982d0494120d52f152141af1b3932935a6458d972')
    d='56be63a2bae53a9d0469351d53eadcbf953b57747a007ffbe4a63e24d1bea45d'
    receipt('scope',r,d)
    order=get('cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_B01_SCOPE_PC_20261228.md',d).decode('utf-8-sig')
    items=re.findall(r'^(C\d+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    check('explicit files',len(items),24)
    check('unique IDs',len({k for k,p,s in items}),24)
    rows={k:get(p,s) for k,p,s in items}
    for a,b in [('C2400','C2401'),('C2591','C2592'),('C2650','C2651'),('C2903','C2904'),('C2905','C2906')]:
        receipt(b,rows[b],sha(rows[a]))
    check('C2700 instruction',json.loads(rows['C2700'])['id'],'01a2b85f-e079-75c2-b9b1-13d739ac3384')
    print('PC only. 24 bindings, five pairs and dispatch receipt matched. No job or diagnostic invoked.')
with (W/'records/step0_scope.txt').open('x',encoding='utf-8') as fh,redirect_stdout(fh),redirect_stderr(fh):
    try: main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
