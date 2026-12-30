"""Offline receipt of one completed run118 transcript. No network or research inputs."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
from contextlib import redirect_stdout, redirect_stderr
import ast, hashlib, json, re, sys, traceback
W=Path(__file__).resolve().parent
T=W.parents[1]
logs=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
scripts={
 "B01": [
  "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/COMPUTE_B01.sh",
  "f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7"
 ]
}
digest=lambda b:hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise ValueError(k)
def sha(k,x):
    print(k,x)
    eq(k+' syntax',isinstance(x,str) and bool(re.fullmatch(r'[0-9a-f]{64}',x)),True)
    return x
def fields(k,x,**want):
    for name,v in want.items():
        eq(k+'.'+name,x[name],v)
def logged(stage):
    path=logs/('dev08_118_'+stage+'.txt')
    raw=path.read_bytes()
    print('ORIGINAL',path,digest(raw))
    return raw.decode('utf-8').splitlines(),digest(raw)
def pc(s):
    return datetime.fromtimestamp(s,timezone(timedelta(hours=8))).isoformat()
def run(stage,wrapper,expected_log,parent_digest):
    print('PC receipt',datetime.now().astimezone().isoformat(),stage)
    src=(T/'cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py').read_bytes()
    eq('b01_defer_receipt',digest(src),'61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4')
    constants={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(src).body
               if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
               and n.targets[0].id in ('CK','WL','GPU','HEAD','TABLE','PINS','DEVICES')}
    ck=constants['CK']
    pins=constants['PINS']
    want_job={'stage':stage,'seed':20261008,'checkpoint_sha256':ck}
    spec,pin=scripts[stage]
    eq('request file',digest((T/spec).read_bytes()),pin)
    lines,observed_log=logged(stage)
    eq('merged sha',observed_log,expected_log)
    print('PC markers',lines[0],lines[-1],len(lines))
    eq('PC times',lines[0].startswith('PC_START ') and lines[-1].startswith('PC_END '),True)
    eq('source',lines[1],'SCRIPT '+str((T/spec).resolve()))
    eq('script pin',lines[2],'SCRIPT_SHA256 '+pin)
    eq('start',lines[3:5],['--- remote output ---','1'])
    eq('end',lines[-3],'--- end ---')
    events=[]
    for i,s in enumerate(lines[5:-3],6):
        if not s:continue
        name,payload=s.split(' ',1)
        d=json.loads(payload)
        print('line',i,pc(d.pop('when')),name,d)
        events.append((name,d))
    it=iter(events)
    def take(name,**want):
        tag,d=next(it)
        eq('event',tag,name)
        fields(name,d,**want)
        return d
    def step(name,rc=0):
        take('BEGIN',step=name)
        take('EXIT',step=name,rc=rc)
    take('REQUEST',**want_job)
    parent=None
    if stage!='I01':
        ref,ref_sha=logged('I01')
        eq('I01 original sha',ref_sha,parent_digest)
        c,=[json.loads(s.split(' ',1)[1]) for s in ref if s.startswith('COMPLETE ')]
        fields('parent',c,stage='I01',seed=20261008,checkpoint_sha256=ck,rc=0)
        parent=c['sha']
        ids=c['indices']
        pre={'stage':stage,'indices':ids if stage=='P01' else {'formal':ids['formal']}}
        eq('PREREQUISITES from original',take('PREREQUISITES'),pre)
    space=take('SPACE',required=[40000000000,500000000000])
    eq('volumes',len(space['observed']),2)
    for n,(free,need) in enumerate(zip(space['observed'],space['required'])):
        eq('disk %d %d >= %d'%(n,free,need),free>=need,True)
    if constants['DEVICES'][stage]:
        mb=constants['DEVICES'][stage]
        card=take('CARD',required=mb)
        idx,uid,model,free=[p.strip() for p in card['reading'].split(',')]
        eq('GPU',[idx,uid,model],['1',constants['GPU'],'NVIDIA GeForce RTX 4090'])
        eq('free MiB '+free+' >= '+str(mb),int(free)>=mb,True)
    result={}
    terminal=0
    if stage=='B01':
        take('BEGIN',step='b10')
        terminal=take('EXIT',step='b10')['rc']
        x=take('B10')
        print('B10 disposition from fields',x['status'],'not inferred from return code')
        sha('B10 summary',x['sha'])
        sha('B10 detail',x['detail'])
        fields('B10',x,windows=100,actions=3200,orders=12800,orders_wanted=12800,worker_rc=[0]*8,base_differs_from_certificate=0)
        eq('informative',x['informative']>0,True)
        eq('positive control',0<x['controls_over_1mm']<=x['controls'],True)
        over=bool(x['over_1mm'] or x['top1_changes'])
        eq('B10 verdict',x['status'],'over_line' if over else 'pass')
        eq('b10 exit',terminal,3 if over else 0)
        if not over:
            rank,=[json.loads(s.split(' ',1)[1]) for s in ref if s.startswith('RANK ')]
            eq('rank full and raw',c['rank_sha'],rank['sha'])
            take('RANK_BOUND',sha=rank['sha'])
            take('I01',sha=parent,indices=ids)
            step('receipts')
            result=dict(summary=x['sha'])
    if not terminal:
        if stage!='B01':take('I01',sha=parent,indices=ids)
        z=take('COMPLETE',rc=0,parent=parent,**want_job,**result)
        if stage=='B01':
            for k in ('RANK','B10'):
                sha('bound receipt '+k,z['receipts'][k])
        reported=z.pop('sha')
        eq('complete.json',digest((json.dumps(z,sort_keys=True,allow_nan=False)+'\n').encode()),reported)
    take('END_08',stage=stage,rc=terminal)
    eq('remaining events',list(it),[])
    eq('SSH exit',lines[-2],'SSH_EXIT '+str(terminal))
    eq('run118 exit',wrapper,1 if terminal else 0)
    print(('STOP B01 over_line; no further actions' if terminal else 'RECEIVED '+stage+' rc=0')+' log='+observed_log)
if __name__=='__main__':
    stage,wrapper,log_sha,parent_log=sys.argv[1:]
    if stage!='B01':raise ValueError('B01 only')
    with (W/'records'/('receive_r5_'+stage+'.txt')).open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:run(stage,int(wrapper),log_sha,parent_log)
        except Exception:
            traceback.print_exc()
            sys.exit(1)
