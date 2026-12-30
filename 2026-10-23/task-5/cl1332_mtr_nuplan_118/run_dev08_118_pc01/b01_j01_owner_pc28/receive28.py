"""PC only after the single real exit. Reads the pinned request and its own administrative transcript."""
import ast,contextlib,hashlib,json,re,sys,traceback
from pathlib import Path
from datetime import datetime,timedelta,timezone
W=Path(__file__).resolve().parent
T=W.parents[2]
R=T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
REQUEST=W/'PENDING_J01.sh'
LOG='dev08_cause28_r2_J01.txt'
REQUIRED=[0,2147483648,40000000000,500000000000]
PARENTS={"C3529":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01.txt","902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a"],"C3308":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt","e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2"],"C3587":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt","df7dd2a026721d9ac695ad6bf37e4f89dd8177a6c34d4c12d464b811ebaea021"],"C3580":["cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt","707a0fe982e210c32310c42a9ae1e41eaa0bfbf712504cd4fa877a1724e354ea"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def get(p,h):
    b=p.read_bytes()
    eq(p.name,sha(b),h)
    return b
def config(req):
    t=ast.parse('\n'.join(req.decode().splitlines()[4:-1]))
    a=t.body[-1].value.args[0].args
    eq('only J01',[ast.literal_eval(x) for x in a[:4]],['J01',0,REQUIRED,[0]*4])
    pins=ast.literal_eval(a[-1])
    def literal(k):
        v,=[ast.literal_eval(s.value) for s in t.body if isinstance(s,ast.Assign) and
            isinstance(s.targets[0],ast.Name) and s.targets[0].id==k]
        return v
    def event(k,n):
        p,h=PARENTS[k]
        return json.loads(get(T/p,h).splitlines()[n-1].split(b' ',1)[1])
    d,g,f,b=event('C3529',11),event('C3308',6),event('C3587',11),event('C3580',6)
    eq('external roles',sorted(pins),['D01','F01','G01'])
    eq('review bindings',pins==literal('EXACT')==dict(D01=d['proof'],G01=g['link'],F01=f['proof']),True)
    eq('G01 parts',literal('G_PARTS')==g['parts_pin'],True)
    eq('precision stop only',literal('PRECISION')['proof']==d['proof'] and literal('D_RULES')==b['rules'],True)
def check(raw,reqsha,pc_rc):
    lines=raw.decode('utf8').splitlines()
    eq('header',lines[1:5]==['SCRIPT '+str(REQUEST),'SCRIPT_SHA256 '+reqsha,'--- remote output ---','1'],True)
    eq('envelope',[lines[0].split()[0],lines[-3],lines[-1].split()[0]],['PC_START','--- end ---','PC_END'])
    start,end=(datetime.fromisoformat(l.split(' ',1)[1]) for l in (lines[0],lines[-1]))
    eq('PC clock',start<=end and start.utcoffset()==end.utcoffset()==timedelta(hours=8),True)
    print('PC interval',start.isoformat(),end.isoformat())
    events=[s.split(' ',1) for s in lines[5:-3] if s.strip()]
    tags=['RESOURCES','PLAN','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG']
    eq('stages',[k for k,s in events],tags)
    points=[]
    fields=['when host python packages devices free_B host_B gpu1_mib','when stage required workers owed',
            'when stage','when stage rc','when stage rc state proof workers rules','when stage rc']
    for (tag,s),names in zip(events,fields):
        a=json.loads(s)
        eq(tag+' canonical',json.dumps(a,sort_keys=True,allow_nan=False)==s,True)
        eq(tag+' keys',set(a)==set(names.split()),True)
        if tag!='RESOURCES':eq(tag+' stage',a['stage'],'J01')
        print(tag,datetime.fromtimestamp(a['when'],timezone(timedelta(hours=8))).isoformat())
        points.append(a)
    res,plan,begin,proc,review,end=points
    eq('host',res['host'],'newslab-118-server')
    eq('packages',sorted(res['packages']),['numpy','torch'])
    eq('devices',len(res['devices']),2)
    eq('CPU',res['gpu1_mib'],None)
    eq('volumes',len(res['free_B']),2)
    have=[0,res['host_B'],*res['free_B']]
    print('S08.FREE observed',have,'expected minimum',REQUIRED)
    eq('S08.FREE',all(type(x) is int and x>=y for x,y in zip(have,REQUIRED)),True)
    eq('plan',json.dumps([plan['workers'],plan['required'],plan['owed']]),json.dumps([0,REQUIRED,[0]*4]))
    eq('proof',type(review['proof']) is str and bool(re.fullmatch('[0-9a-f]{64}',review['proof'])),True)
    bits=review['rules']
    eq('native N1-N4',type(bits) is dict and list(bits)==['N1','N2','N3','N4'] and
       all(type(x) is bool for x in bits.values()),True)
    rc=0 if all(bits.values()) else 3
    state='criteria_stop' if rc else 'checked'
    eq('S08.EXIT',json.dumps([proc['rc'],review['rc'],review['workers'],review['state'],end['rc'],lines[-2],pc_rc]),
       json.dumps([rc,rc,0,state,rc,'SSH_EXIT '+str(rc),int(rc!=0)]))
    return state,bits
def main(reqsha,rawsha,wrapper_rc):
    req=get(REQUEST,reqsha)
    config(req)
    raw=get(R/LOG,rawsha)
    result=check(raw,reqsha,int(wrapper_rc))
    eq('request unchanged',sha(REQUEST.read_bytes()),reqsha)
    eq('log unchanged',sha((R/LOG).read_bytes()),rawsha)
    print('ADMIN_ONLY J01',result[0],json.dumps(result[1],sort_keys=True),'D01/B01/P01 retained. No release.')
if __name__=='__main__':
    with (W/'records/receive_J01.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main(*sys.argv[1:])
        except Exception:traceback.print_exc();sys.exit(1)
