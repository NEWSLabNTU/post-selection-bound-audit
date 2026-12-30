"""PC acceptance of an issued F01 or J01 only after true exit. No transfer, no launch."""
import contextlib,hashlib,sys,traceback,re,json,ast
from pathlib import Path
from datetime import datetime,timezone,timedelta
W=Path(__file__).resolve().parent
R=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')
def eq(label,obs,expected):
    print(label,'observed',obs,'expected',expected,flush=True)
    if obs!=expected:raise ValueError(label)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
    b=p.read_bytes()
    eq(p.name,sha(b),pin)
    return b
def check(tag,req_pin,raw_pin,returncode):
    q=W/('PENDING_'+tag+'.sh')
    code=read(q,req_pin)
    text=code.decode().splitlines()
    module=ast.parse('\n'.join(text[4:-1]))
    args=module.body[-1].value.args[0].args
    n,card,ram=(3,10752,20) if tag=='F01' else (0,0,2)
    expected=[card,ram*2**30,40000000000,500000000000]
    eq('approved resources',[ast.literal_eval(arg) for arg in args[:4]],[tag,n,expected,[0]*4])
    ancestor=ast.literal_eval(args[-1])
    eq('required parents',sorted(ancestor),['G01'] if n else ['D01','F01','G01'])
    eq('pins',all(re.fullmatch('[0-9a-f]{64}',pin) for pin in ancestor.values()),True)
    origin=read(R/'dev08_cause28_r2_G01_reconcile01.txt','e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2')
    projection=json.loads(origin.decode().splitlines()[5].split(' ',1)[1])
    eq('same G01 admin binding',ancestor['G01']==projection['link'],True)
    eq('same G01 parts',[ast.literal_eval(a.value)==projection['parts_pin'] for a in module.body if isinstance(a,ast.Assign) and ast.unparse(a.targets[0])=='G_PARTS'],[True])
    if n:eq('F01 approved candidate',req_pin,'0a16afbb3a6ebd1ebabfb80db19d1e80ffe103e2d997dbbe310fc6eb2d38eeb1')
    p=R/('dev08_cause28_r2_'+tag+'.txt')
    raw=read(p,raw_pin)
    lines=raw.decode().splitlines()
    eq('wrapper',lines[1:5],['SCRIPT '+str(q),'SCRIPT_SHA256 '+req_pin,'--- remote output ---','1'])
    eq('head/tail',[lines[0].split()[0],lines[-3],lines[-1].split()[0]],['PC_START','--- end ---','PC_END'])
    start,end=(datetime.fromisoformat(v.split(' ',1)[1]) for v in (lines[0],lines[-1]))
    eq('times',start<=end and start.utcoffset()==end.utcoffset()==timedelta(hours=8),True)
    print('PC interval',start.isoformat(),end.isoformat())
    events=[v.split(' ',1) for v in lines[5:-3] if v.strip()]
    labels=['RESOURCES','PLAN']+(['RESOURCES'] if n else [])+['BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG']
    eq('tags',[k for k,_ in events],labels)
    points=[json.loads(v) for k,v in events]
    for label,item in zip(labels,points):
        print(label,datetime.fromtimestamp(item['when'],timezone(timedelta(hours=8))).isoformat())
        if label=='RESOURCES':
            eq('host',item['host'],'newslab-118-server')
            eq('versions',sorted(item['packages']),['numpy','torch'])
            eq('volumes',len(item['free_B']),2)
            if not n:eq('no card',item['gpu1_mib'],None)
            actual=[item['gpu1_mib'] if n else 0,item['host_B'],*item['free_B']]
            print('S08.FREE observed',actual,'expected minimum',expected)
            eq('S08.FREE',all(h>=e for h,e in zip(actual,expected)),True)
        else:eq('stage '+label,item['stage'],tag)
    plan=points[1]
    eq('plan',[plan['workers'],plan['required'],plan['owed']],[n,expected,[0]*4])
    proc,review,terminal=points[-3:]
    rc=proc['rc']
    eq('application',rc in ((0,) if n else (0,3)),True)
    state='checked' if rc==0 else 'criteria_stop'
    eq('S08.EXIT',[review['state'],review['workers'],review['rc'],terminal['rc'],lines[-2],int(returncode)],
                  [state,n,rc,rc,'SSH_EXIT '+str(rc),int(rc!=0)])
    eq('S08.KEY proof format',bool(re.fullmatch('[0-9a-f]{64}',review['proof'])),True)
    eq('approved request unchanged',sha(q.read_bytes()),req_pin)
    eq('record unchanged',sha(p.read_bytes()),raw_pin)
    print('ADMIN_ONLY',tag,state,'only after in-domain validation. No row, label, verdict detail or new authority.')
if __name__=='__main__':
    t,req,raw,rc=sys.argv[1:]
    if t not in ('F01','J01'):raise SystemExit('unknown stage')
    with (W/'records'/('receive_'+t+'.txt')).open('x',encoding='utf-8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:check(t,req,raw,rc)
        except Exception:traceback.print_exc();sys.exit(1)
