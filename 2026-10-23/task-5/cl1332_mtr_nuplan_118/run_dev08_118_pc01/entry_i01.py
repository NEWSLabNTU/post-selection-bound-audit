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
    rc=read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_I01_20261228.txt','acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024').decode('utf-8-sig').splitlines()
    sha='05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513'
    eq('last',rc[-1],'RESULT: PASS')
    eq('filled',rc[1],'draft sha256 after fill: '+sha)
    order=read('cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_I01_20261228.md',sha).decode('utf-8-sig')
    lines=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    eq('count',len(lines),51)
    eq('unique',len({k for k,p,v in lines}),51)
    rows={k:read(p,v) for k,p,v in lines}
    for a,b in [('C2400','C2401'),('C2403','C2408'),('C2420','C2421'),('C2507','C2508'),('C2536','C2537')]:
        rr=rows[b].decode('utf-8-sig').splitlines()
        eq(b,rr[-1],'RESULT: PASS')
        eq(b+' fill',rr[1],'draft sha256 after fill: '+h(rows[a]))
    owner=json.loads(rows['C2402'])['item']
    eq('owner',owner['id'],'01a2b818-8e7c-7430-bfe5-5fe91f2487fb')
    eq('scope','同意，代转两项无标签工作' in owner['content'][0]['text'],True)
    msg=json.loads(rows['C2558'])
    eq('issuer',msg['thread'],'01a2374b-9adf-7122-8e4f-82852e1ca366')
    eq('wrapper',h(rows['C2042']),'93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    eq('request',h(rows['C2545']),'86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5')
    eq('text',h(rows['C2545']) in msg['text'] and 'dev08_118_I01.txt' in msg['text'],True)
    eq('original body',rows['C2545'].splitlines()[4:-1]==rows['C2538'].splitlines(),True)
    eq('approved verification',rows['C2560'].decode().splitlines()[-1],'RESULT: PASS')
    eq('original PC fixture',rows['C2542'].decode().splitlines()[-1],'PASS PC fixtures only. No SSH, GPU, site materials or job execution.')
    for p,v in [('cl1332_mtr_nuplan_118/run_k407_118_pc01/records/receive_F.txt','de146c83a34dce3e9f5aa0d1a6d836c6236aa9d0aa7cc41a8fd260a00f8365bc'),('cl1332_mtr_nuplan_118/run_k407_118_pc01/records/receive_C.txt','e68c89935ec88bb838ad1ed9b6e65192f031aae63bdae71d21972c5f4a7b4b3d')]:
        read(p,v)
    log=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt'
    eq('records',log.parent.is_dir(),True)
    eq('I01 record already taken',os.path.lexists(log),False)
    print('PASS I01 step 0')
with (W/'records/entry_i01.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
