"""Static supplemental source receipts only. No import of any referenced program."""
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
import hashlib,sys,traceback,re
W=Path(__file__).resolve().parent
T=W.parents[1]
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise ValueError(k)
def fetch(p,d):
    data=(T/p).read_bytes()
    check(p,hashlib.sha256(data).hexdigest(),d)
    return data
def pairs(data):
    return re.findall(r'^(C\d+) \| sha \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',data.decode('utf-8-sig'),re.M)
def main():
    sha='d81858653b9d2af9b3a2770d1cdeb45b924570d738e7505cd5d247ccde204360'
    receipt=fetch('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ADD_DEV08_PC_SOURCE_20261228.txt','112c14862516cbed4078021046518a91ff6d45cf0c3ea7e8eae5614e0f2d3a25').decode('utf-8-sig').splitlines()
    check('last',receipt[-1],'RESULT: PASS')
    check('filled',receipt[1],'draft sha256 after fill: '+sha)
    refs=pairs(fetch('cl_mainline_coord_resume_20261226/takeover/ADD_DEV08_PC_SOURCE_20261228.md',sha))
    check('count',len(refs),16)
    check('unique IDs',len(set(k for k,_,_ in refs)),16)
    old=pairs(fetch('cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_B01_SCOPE_PC_20261228.md','56be63a2bae53a9d0469351d53eadcbf953b57747a007ffbe4a63e24d1bea45d'))
    seen={k:(p,s) for k,p,s in old}
    seen['C2907']=(r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_B01_SCOPE_PC_20261228.md','56be63a2bae53a9d0469351d53eadcbf953b57747a007ffbe4a63e24d1bea45d')
    seen['C2908']=(r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt','86f99aa36133653c8189300982d0494120d52f152141af1b3932935a6458d972')
    for k,p,s in refs:
        if k in seen:
            check(k+' prior verified source and pin',(p,s),seen[k])
        else:
            fetch(p,s)
    print('Supplement matched. Previously closed bindings credited. No scientific program executed.')
with (W/'records/step0_add.txt').open('x',encoding='utf-8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
