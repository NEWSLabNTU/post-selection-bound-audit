from pathlib import Path
from datetime import datetime
from contextlib import redirect_stdout,redirect_stderr
import os,re,hashlib,json,sys,traceback
W=Path(__file__).resolve().parent
T=W.parents[1]
h=lambda b:hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b: raise ValueError(k)
def read(p,v):
    raw=(T/p).read_bytes()
    eq(p,h(raw),v)
    return raw
def main():
    print('PC',datetime.now().astimezone().isoformat())
    rc=read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_118_DEV08_REPORT_ONLY_20261228.txt','efa22ae26f70f8ffdbbac6f02d3ea8d26f11b39b8b996b10c886e4c20fb4c799').decode('utf-8-sig').splitlines()
    sha='f5cbe3d21c67168628db3c63ccb15bf899a34b6e02315782cd7821422f664f7f'
    eq('last',rc[-1],'RESULT: PASS')
    eq('filled',rc[1],'draft sha256 after fill: '+sha)
    order=read('cl_mainline_coord_resume_20261226/takeover/RESOLVE_118_DEV08_REPORT_ONLY_20261228.md',sha).decode('utf-8-sig')
    lines=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    eq('count',len(lines),23)
    eq('unique',len({k for k,p,v in lines}),23)
    rows={k:read(p,v) for k,p,v in lines}
    for a,b in [('C2591','C2592'),('C2608','C2609'),('C2625','C2626'),('C2650','C2651')]:
        rr=rows[b].decode('utf-8-sig').splitlines()
        eq(b,rr[-1],'RESULT: PASS')
        eq(b+' fill',rr[1],'draft sha256 after fill: '+h(rows[a]))
    eq('original order',json.loads(rows['C2700'])['id'],'01a2b85f-e079-75c2-b9b1-13d739ac3384')
    eq('receipt first refusal retained',rows['C2859'].decode('utf-8-sig').splitlines()[-1],'RESULT: REFUSE')
    eq('first refusal reason','line 28: digest 26a14d0d28cd' in rows['C2859'].decode(),True)
    x=rows['C2800'].decode('utf-8-sig').splitlines()[20]
    y=rows['C2802'].decode('utf-8-sig').splitlines()[108]
    print('original C2800 L21',x)
    print('original C2802 L109',y)
    eq('L21 record',x.split(' ',1)[0],'COMPLETE')
    sha=json.loads(x.split(' ',1)[1])['sha']
    eq('L109 identity',y,'complete.json observed '+sha+' expected '+sha)
    eq('old L28 printed bare value',sha in rows['C2858'].decode('utf-8-sig').splitlines()[27],True)
    eq('source audit',rows['C2814'].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    print('PASS report correction PC only')
with (W/'records/step0_docs.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
