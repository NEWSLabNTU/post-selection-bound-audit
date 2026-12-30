"""PC only. Accept the two new-root transcripts after actual wrapper exit; no connection.
Only a fully checked G01 can supply a candidate F01 parent. Not an execution ticket.
"""
from pathlib import Path
import contextlib,hashlib,sys,traceback,re,json,ast
from datetime import datetime,timezone,timedelta
W=Path(__file__).resolve().parent
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')
A=Path('cl_mainline_coord_resume_20261226/takeover/ORDER_118_CAUSE28_NEW_ROOT_20261228.md')
PINS={'D01':'54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec','G01':'dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086'}
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(k)
def receive(tag,pin,local_rc):
    eq('order',sha(A.read_bytes()),'12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed')
    request=W/('REQ_'+tag+'.sh')
    eq('request',sha(request.read_bytes()),PINS[tag])
    p=R/('dev08_cause28_r2_'+tag+'.txt')
    b=p.read_bytes()
    eq('raw',sha(b),pin)
    lines=b.decode('utf-8').splitlines()
    eq('header',lines[1:5],['SCRIPT '+str(request),'SCRIPT_SHA256 '+PINS[tag],'--- remote output ---','1'])
    eq('record',lines[0].startswith('PC_START ') and lines[-1].startswith('PC_END ') and lines[-3]=='--- end ---',True)
    start,stop=[datetime.fromisoformat(l.split(' ',1)[1]) for l in (lines[0],lines[-1])]
    eq('time',start<=stop,True)
    events=[v.split(' ',1) for v in lines[5:-3] if v.strip()]
    eq('events',[v[0] for v in events],['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    items=[json.loads(v) for k,v in events]
    before,plan,last,begin,proc,review,end=items
    n,g,ram=(3,10752,48) if tag=='D01' else (4,4608,12)
    required=[g,ram*2**30,40000000000,500000000000]
    eq('identity',[x['stage'] for x in (plan,begin,proc,review,end)],[tag]*5)
    eq('plan',[plan['workers'],plan['required'],plan['owed']],[n,required,[0]*4])
    for sample in [before,last]:
        eq('machine',sample['host'],'newslab-118-server')
        eq('package keys',sorted(sample['packages']),['numpy','torch'])
        eq('volume samples',len(sample['free_B']),2)
        readings=[sample['gpu1_mib'],sample['host_B'],*sample['free_B']]
        print('S08.FREE observed',readings,'expected at least',required)
        eq('S08.FREE sufficient',all(a>=b for a,b in zip(readings,required)),True)
    rc=proc['rc']
    eq('applicable result',rc in ((0,3) if tag=='D01' else (0,)),True)
    status='checked' if rc==0 else 'criteria_stop'
    eq('S08.EXIT',[review['state'],review['workers'],review['rc'],end['rc'],lines[-2],local_rc],
       [status,n,rc,rc,'SSH_EXIT '+str(rc),int(rc!=0)])
    proof=review['proof']
    eq('S08.KEY reviewed projection',type(proof) is str and bool(re.fullmatch('[a-f0-9]{64}',proof)),True)
    print('S08.KEY worker exits, original keys, controls, flags and per-stage fields enforced on 118 in collect before REVIEW. Not independently exported.')
    print('PC times',start.isoformat(),stop.isoformat())
    for k,x in zip([k for k,_ in events],items):
        print(k,datetime.fromtimestamp(x['when'],timezone(timedelta(hours=8))).isoformat())
    eq('raw unchanged',sha(p.read_bytes()),pin)
    if tag=='G01' and rc==0:
        original=(W/'REQ_F01.sh.in').read_bytes()
        eq('template',sha(original),'e104672dc21fcfb3b7b13596914a34a802804f7618e55a72d520e9a195bd3a48')
        token=b'@G01_PROOF@'
        eq('single placeholder',original.count(token),1)
        new=original.replace(token,proof.encode('ascii'))
        eq('binding only',new.replace(proof.encode('ascii'),token)==original,True)
        eq('wire',new.replace(b'\r\n',b'\n')==new,True)
        ast_root=ast.parse('\n'.join(new.decode().splitlines()[4:-1]))
        args=ast_root.body[-1].value.args[0].args
        eq('target',ast.literal_eval(args[0]),'F01')
        eq('only G01',ast.literal_eval(args[-1])=={'G01':proof},True)
        target=W/'REQ_F01.sh'
        with target.open('xb') as f:f.write(new)
        eq('candidate',sha(target.read_bytes()),sha(new))
        eq('template remains',sha((W/'REQ_F01.sh.in').read_bytes()),sha(original))
        print('PC candidate only, requires separate review and authorization.')
    print('ADMIN_ONLY',tag,status,'no access to individual rows or additional verdict')
if __name__=='__main__':
    tag,pin,rc=sys.argv[1:]
    if tag not in PINS:raise SystemExit('unknown')
    with (W/'records'/('receive_'+tag+'_r2.txt')).open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:receive(tag,pin,int(rc))
        except Exception:traceback.print_exc();sys.exit(1)
