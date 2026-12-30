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
    rc=read('cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt','407f059c98e1b845714a257029aecc78c24afd42610f12a43334dc15e1fe6d53').decode('utf-8-sig').splitlines()
    sha='2f790aba2f95aea10ff08e683fdafaa3ce44e471be7c481c641633f283b71ab2'
    eq('last',rc[-1],'RESULT: PASS')
    eq('filled',rc[1],'draft sha256 after fill: '+sha)
    order=read('cl_mainline_coord_resume_20261226/takeover/ORDER_118_B01_COMPUTE_20261228_r5.md',sha).decode('utf-8-sig')
    lines=re.findall(r'^(C[0-9]+) \| (?:sha|exec) \| T5\\([^|\r\n]+) \| ([a-f0-9]{64})\r?$',order,re.M)
    eq('count',len(lines),51)
    eq('unique',len({k for k,p,v in lines}),51)
    rows={k:read(p,v) for k,p,v in lines}
    for a,b in [('C2400','C2401'),('C2570','C2571'),('C2591','C2592'),('C2595','C2596'),('C2608','C2609'),('C2566','C2567')]:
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
    for code,k,i,needle in [('C2629','C2429',12,'只有整套通过才写 RANK、B10 回执'),('C2630','C2608',18,'B10 超线或任一非零返回保留原事件与退出先停报')]:
        path,=[p for name,p,v in lines if name==k]
        eq(code+' text',f'{code} | line | T5\\{path} | {i} | contains "{needle}"' in order,True)
        eq(code+' reference',needle in rows[k].decode('utf-8-sig').splitlines()[i-1],True)
    for code,k,i in [('C2631','C2622',4),('C2632','C2429',12)]:
        path,=[p for name,p,v in lines if name==k]
        eq(code+' plan',f'{code} | plan | {Path(path).name}:{i}' in order,True)
        print(code,rows[k].decode('utf-8-sig').splitlines()[i-1])
    eq('synthetic',rows['C2624'].decode('utf8').splitlines()[-1],'RESULT: PASS')
    body=rows['C2621'].splitlines()
    eq('shell',body[:4],rows['C2604'].splitlines()[:4])
    eq('stage',body[3].split()[-2].decode(),'B01')
    eq('entry',body[4:-1]==rows['C2620'].splitlines(),True)
    eq('record','[C2621] 的绝对路径、dev08_118_B01.txt、--timeout 43200' in order,True)
    t=(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt').read_bytes().decode().splitlines()
    eq('T01',t[2],'SCRIPT_SHA256 8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617')
    card,=[json.loads(row[5:]) for row in t if row.startswith('CARD ')]
    eq('first GPU',[p.strip() for p in card['reading'].split(',')],['1','GPU-911e7491-9515-5b40-860a-2a3e24c60be8','NVIDIA GeForce RTX 4090','18996'])
    eq('GPU budget 4608 + 9216',18996>=4608+9216,True)
    eq('B01 used',os.path.lexists(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt'),False)
    prefix=json.loads(rows['C2600'])
    correct=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt'
    eq('I01 source',str(T/prefix['log']),str(correct))
    log=correct.read_bytes().decode().splitlines()
    eq('I01 prefix length',len(prefix['lines']),12)
    eq('I01 current prefix',log[:12],prefix['lines'])
    eq('I01 request',log[2],'SCRIPT_SHA256 86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5')
    eq('no STOP',any(l.startswith('STOP ') for l in log),False)
    for i,role,d in [(9,'formal','cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb'),(12,'certificate','22b3767f4a9393efb99485bf788def69a9f7b8cb97335655dab059fc2e817e98')]:
        key,value=log[i].split(' ',1)
        z=json.loads(value)
        eq('index exit',[key,z['step'],z['rc']],['EXIT','index_'+role,0])
        key,value=log[i+1].split(' ',1)
        z=json.loads(value)
        eq('index',[key,z['role'],z['sha'],z['windows'],z['actions']],['INDEXED',role,d,2915,2563170])
    eq('shared evidence',all(str(v) in rows['C2601'].decode() for v in [json.loads(log[7].split(' ',1)[1])['t124'],json.loads(log[10].split(' ',1)[1])['sha']]),True)
    print('PASS r5 B01 51 file digests + 2 lines + 2 plan references.')
with (W/'records/step0_b01_r5.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:main()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
