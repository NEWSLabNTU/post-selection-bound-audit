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
    rc=read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt','f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd').decode('utf-8-sig').splitlines()
    sha='705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c'
    eq('last',rc[-1],'RESULT: PASS')
    eq('filled',rc[1],'draft sha256 after fill: '+sha)
    order=read('cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_PARALLEL_20261228_r3.md',sha).decode('utf-8-sig')
    lines=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    eq('count',len(lines),52)
    eq('unique',len({k for k,p,v in lines}),52)
    rows={k:read(p,v) for k,p,v in lines}
    for a,b in [('C2400','C2401'),('C2570','C2571'),('C2584','C2585'),('C2591','C2592'),('C2192','C2193'),('C2566','C2567')]:
        rr=rows[b].decode('utf-8-sig').splitlines()
        eq(b,rr[-1],'RESULT: PASS')
        eq(b+' fill',rr[1],'draft sha256 after fill: '+h(rows[a]))
    eq('C2599 line claim', r'C2599 | line | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_118_DEV08_FOLLOW_20261228_r3.md | 13 | contains "和既定主机身份执行一次"' in order, True)
    eq('C2599 observed', '和既定主机身份执行一次' in rows['C2570'].decode('utf-8-sig').splitlines()[12],True)
    eq('claims',len(lines)+1,53)
    parallel=json.loads(rows['C2590'])
    eq('speaker',parallel['type'],'userMessage')
    eq('instruction',parallel['id'],'01a2b844-d42f-73f0-95c9-b219693ddc71')
    eq('parallel instruction','没有依赖的就并行做，显存够用就启动' in parallel['content'][0]['text'],True)
    for k in ['C2587','C2594']: eq(k,rows[k].decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
    owner=json.loads(rows['C2402'])['item']
    eq('owner',owner['id'],'01a2b818-8e7c-7430-bfe5-5fe91f2487fb')
    eq('scope','同意，代转两项无标签工作' in owner['content'][0]['text'],True)
    eq('wrapper',h(rows['C2042']),'93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    eq('approved verification',rows['C2560'].decode().splitlines()[-1],'RESULT: PASS')
    eq('original PC fixture',rows['C2542'].decode().splitlines()[-1],'PASS PC fixtures only. No SSH, GPU, site materials or job execution.')
    for k,stage,timeout,expected in (
        ('C2546','T01',14400,'9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83'),
        ('C2548','P01',28800,'a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9'),
        ('C2547','B01',28800,'416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38')):
        eq(stage+' sha',h(rows[k]),expected)
        script=rows[k].decode().splitlines()
        eq('stage',script[3].split()[-2],stage)
        eq('original body',script[4:-1]==rows['C2538'].decode().splitlines(),True)
        log='dev08_118_'+stage+'.txt'
        eq('parameters','['+k+']、'+log+'、--timeout '+str(timeout) in order,True)
        path=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'/log
        eq('log base',path.parent.is_dir(),True)
        eq('reserved '+log,os.path.lexists(path),False)
    print('PASS parallel r3 PC step 0, 52 file bindings + C2599. Original scripts need I01 receipt, not each other.')
with (W/'records/step0_parallel.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
