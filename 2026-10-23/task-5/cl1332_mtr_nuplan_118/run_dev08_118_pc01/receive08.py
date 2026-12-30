"""Offline receipt of one completed run118 transcript. No network or research inputs."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
from contextlib import redirect_stdout, redirect_stderr
import ast, hashlib, json, re, sys, traceback
W=Path(__file__).resolve().parent
T=W.parents[1]
logs=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
scripts={
 "I01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_I01.sh",
  "86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"
 ],
 "T01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_T01.sh",
  "9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83"
 ],
 "P01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_P01.sh",
  "a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9"
 ],
 "B01": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_B01.sh",
  "416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"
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
    src=(T/'cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py').read_bytes()
    eq('gate08',digest(src),'100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0')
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
        take('I01',sha=parent,indices=ids)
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
    if stage=='I01':
        reuse=take('REUSE',windows_sha=constants['WL'],list_sha=pins['t3_r1/T3_LIST.json'])
        sha('editor',reuse['editor'])
        sha('T124',reuse['t124'])
        eq('common list',reuse['list_sha'],pins['t124_r1/T3_LIST.json'])
        ids={}
        for role in ('formal','certificate'):
            step('index_'+role)
            row=take('INDEXED',role=role,windows=2915,actions=2563170)
            ids[role]=sha(role,row['sha'])
        eq('distinct',ids['formal']!=ids['certificate'],True)
        step('rank')
        r=take('RANK',mismatch=0,order=0)
        eq('rank action total',sum(r['counts'].values()),2563170)
        eq('native',r['counts']['S0'],2915)
        print('controls: gate_rank requires controls == controls_refused > 0 before RANK; individual counts not projected')
        step('ties')
        t=take('TIES')
        eq('ties windows within support',0<=t['windows']<=2915,True)
        eq('replacements',t['counts']['replacements'],r['counts']['R'])
        result=dict(ledgers=constants['TABLE'],headers=constants['HEAD'],inputs_receipt=reuse['t124'],
                    list_sha=reuse['list_sha'],windows=constants['WL'],cache=pins['cache/INDEX.json'],
                    actions=2563170,n_windows=2915,indices=ids,rank_sha=sha('rank',r['sha']),ties_sha=sha('ties',t['sha']))
    elif stage=='T01':
        step('t3')
        x=take('T3',repeat=True,support=True,control=True,workers=[0,0])
        changes=0
        for arm,n in [('A',959),('B',3100)]:
            for p in ('R0prime','P1','P2','P3'):
                name=arm+' '+p
                a=x['table'][name]
                fields(name,a,inputs=n,nonfinite=0)
                eq(name+'.accounting',a['compared']+a['skipped'],n)
                if p=='R0prime':
                    fields(name,a,compared=n,changed=0)
                else:
                    changes+=a['changed']
        eq('T3 classification',x['status'],'sensitive_to_padding' if changes else 'invariant')
        result=dict(summary=sha('T3',x['sha']),status=x['status'])
    elif stage=='P01':
        step('format')
        x=take('PACKING',schema='cl787-packing-v1',formal_sha256=ids['formal'],certificate_sha256=ids['certificate'],
               actions=2563170,top1_flips=6,status='hold')
        sha('differences',x['differences_sha256'])
        mm=x['max_xy_mm']
        eq('all modes coordinate status',x['status'],'hold' if mm>1 else 'investigate' if mm>0.1 else 'ready')
        compact={k:v for k,v in x.items() if k!='receipt'}
        eq('packing receipt',digest((json.dumps(compact,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()),x['receipt'])
        result=dict(receipt=x['receipt'],status=x['status'])
    elif stage=='B01':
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
            step('receipts')
            result=dict(summary=x['sha'])
    if not terminal:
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
    if stage not in scripts:raise ValueError('stage')
    with (W/'records'/('receive_'+stage+'.txt')).open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:run(stage,int(wrapper),log_sha,parent_log)
        except Exception:
            traceback.print_exc()
            sys.exit(1)
