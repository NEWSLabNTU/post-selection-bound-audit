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
    rc=read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt','f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f').decode('utf-8-sig').splitlines()
    sha='2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3'
    eq('last',rc[-1],'RESULT: PASS')
    eq('filled',rc[1],'draft sha256 after fill: '+sha)
    order=read('cl_mainline_coord_resume_20261226/takeover/ORDER_DEV08_EARLY_COMPUTE_20261228.md',sha).decode('utf-8-sig')
    lines=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    eq('count',len(lines),53)
    eq('unique',len({k for k,p,v in lines}),53)
    rows={k:read(p,v) for k,p,v in lines}
    for a,b in [('C2400','C2401'),('C2570','C2571'),('C2591','C2592'),('C2595','C2596'),('C2566','C2567')]:
        rr=rows[b].decode('utf-8-sig').splitlines()
        eq(b,rr[-1],'RESULT: PASS')
        eq(b+' fill',rr[1],'draft sha256 after fill: '+h(rows[a]))
    owner=json.loads(rows['C2402'])['item']
    eq('owner',owner['id'],'01a2b818-8e7c-7430-bfe5-5fe91f2487fb')
    eq('scope','同意，代转两项无标签工作' in owner['content'][0]['text'],True)
    eq('wrapper',h(rows['C2042']),'93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    command=json.loads(rows['C2590'])
    eq('owner parallel',command['id'],'01a2b844-d42f-73f0-95c9-b219693ddc71')
    eq('concurrency','没有依赖的就并行做，显存够用就启动' in command['content'][0]['text'],True)
    eq('synthetic',rows['C2607'].decode('utf8').splitlines()[-1],'RESULT: PASS')
    for k in ('C2605','C2601','C2602','C2603','C2604'):
        eq('plan '+k,h(rows[k]) in rows['C2606'].decode('utf8'),True)
    for k,old,stage,timeout in [('C2602','C2546','T01',28800),('C2603','C2548','P01',43200),('C2604','C2547','B01',43200)]:
        script=rows[k].splitlines()
        eq('shell '+stage,script[:4],rows[old].splitlines()[:4])
        eq('stage',script[3].split()[-2].decode(),stage)
        eq('entry '+stage,script[4:-1]==rows['C2601'].splitlines(),True)
        log='dev08_118_'+stage+'.txt'
        eq('parameters','['+k+']、'+log+'、--timeout '+str(timeout) in order,True)
        path=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'/log
        eq('log base',path.parent.is_dir(),True)
        eq('reserved '+log,os.path.lexists(path),False)
    prefix=json.loads(rows['C2600'])
    correct=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt'
    eq('I01 source',str(T/prefix['log']),str(correct))
    log=correct.read_bytes().decode().splitlines()
    eq('I01 prefix length',len(prefix['lines']),12)
    eq('I01 current prefix',log[:12],prefix['lines'])
    eq('I01 request',log[2],'SCRIPT_SHA256 '+h(rows['C2545']))
    eq('no STOP',any(l.startswith('STOP ') for l in log),False)
    for i,role,d in [(9,'formal','cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb'),(12,'certificate','22b3767f4a9393efb99485bf788def69a9f7b8cb97335655dab059fc2e817e98')]:
        key,value=log[i].split(' ',1)
        z=json.loads(value)
        eq('index exit',[key,z['step'],z['rc']],['EXIT','index_'+role,0])
        key,value=log[i+1].split(' ',1)
        z=json.loads(value)
        eq('index',[key,z['role'],z['sha'],z['windows'],z['actions']],['INDEXED',role,d,2915,2563170])
    eq('shared evidence',all(str(v) in rows['C2601'].decode() for v in [json.loads(log[7].split(' ',1)[1])['t124'],json.loads(log[10].split(' ',1)[1])['sha']]),True)
    print('PASS early 53. T01 P01 ready. B01 separate RANK and GPU check.')
with (W/'records/step0_early.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
