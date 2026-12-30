"""P06 29A, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[1]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C3126": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3127": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C3324": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C4120": [
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
  "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept29.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        f=T/path
        eq(k+' exists',f.is_file(),True)
        b=f.read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=read(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    import types, traceback
    from copy import deepcopy
    pins.update(C4122=(str(W/'PLAN_P06_29A.md'),sys.argv[2]), C4123=(str(W/'CLAIMS_PLAN_P06_29A.txt'),sys.argv[3]))
    def module(k,name):
        raw='\n'.join(read(k))+'\n'
        m=types.ModuleType(name)
        m.__file__=str(T/pins[k][0])
        exec(compile(raw,m.__file__,'exec'),m.__dict__)
        return m
    def h(x):return hashlib.sha256(('fiction-'+x).encode()).hexdigest()
    def projected(x):
        return sha((json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode())
    def source(name):
        return dict(path='fiction/'+name,real='fiction/'+name,sha256=h(name))
    def snapshot(t,home,evo,sh,se):
        def v(k,dev,avail,sectors):
            return dict(resolved=desk.PARENTS[k],writable=True,searchable=True,directory=True,
                        dev=dev,device_id='fixture-'+k,unambiguous=True,bavail=avail,frsize=4096,sectors=sectors)
        return dict(at_ns=t,parents=dict(home=v('home',11,home,sh),evo=v('evo',22,evo,se)))
    def fixture(final):
        row=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate',
                 mode='f3',previous='custodian_initial',probe_bytes_sha256=h('probe'))
        scope={k:row[k] for k in ('step','seed','purpose')}
        if final:scope.update(issue='fiction-only',lease='fiction-period')
        meta=dict(real='fiction/one',dev=11,inode=20,length=41,writable=True)
        obs=dict(scope=scope.copy(),origin='fiction-site',log_meta=dict(meta,regular=True),control_dev=11,
                 rounds=[snapshot(111,60000000,101000000,100,80),snapshot(125,50000000,100000000,109,82)])
        promise=dict(obligation='one',dev=11,kind='promise',total=1000,reflected=100)
        keeper=dict(scope=scope.copy(),station_log=meta.copy(),charges_complete=True,
                    charges=[promise,promise.copy(),dict(obligation='two',dev=22,kind='shared',total=900,reflected=600),
                             dict(obligation='three',dev=11,kind='log',total=88,reflected=20)])
        if not final:return dict(sample=obs,costs=keeper)
        head=dict(last=3,length=41,prefix=h('prefix'))
        keeper.update(custodian='fiction-keeper',pc_log_id='fiction-pc',pc_head=head.copy(),station_head=head.copy(),
                      exclusive=True,unused=True,in_flight=False,womd_clear=True)
        initial=dict(scope=scope.copy(),custodian='fiction-keeper',pc_log_id='fiction-pc',sha256=h('init'),head=head.copy())
        modules=('numpy h5py scoring_entries access_io f3_inputs mtr_binding preconditions order_gate packing_gate '
                 'registered_scores wfledger cl149_gate cl131 cl131.common cl131.scoring wfledger.scoring '
                 'wfledger.storage wfledger.history wfledger.ledger wfledger.radii wfledger.packing').split()
        env=dict(host='fixture',versions=dict(python='fp',numpy='fn',h5py='fh'),python=source('py'),
                 modules={k:source(k) for k in modules})
        environment=dict(scope=scope.copy(),origin='independent-fiction',runtime=deepcopy(env))
        obs.update(runtime=deepcopy(env),request=h('request'))
        reviewed=dict(scope=scope.copy(),row_pin=projected(row),env_pin=projected(environment),keeper_pin=projected(keeper),
                      previous='custodian_initial',previous_pin=h('init'),owner_pin=h('fiction-only'),request=h('request'),
                      fresh_at_handoff=True,host='fixture',python='fiction/py',parents=desk.PARENTS.copy(),log='fiction/one')
        approved=dict(scope=scope.copy(),recipient='fiction-receiver',runtime=deepcopy(env),owner_pin=h('fiction-only'),
                      pins={k:h(k) for k in ['request','worker','launch','spec','probe','bindings']},
                      targets=dict(destination=desk.PARENTS['evo']+'/01_s06_f3',
                                   backup=desk.PARENTS['home']+'/01_s06_f3',log='fiction/one'))
        checks=dict(scope=scope.copy(),recipient='fiction-receiver',detached=True,external_witness=True,
                    owner_scope=('01_s06_f3',20261006,'minimum_usability_gate'),owner_checked=True,
                    all_dependencies_verified=True,pending=[],log_reconciled=True)
        hist=dict(path='fiction/reference',size=11,mtime_s=101)
        return dict(row=row,reviewed=reviewed,environment=environment,keeper=keeper,sample=obs,
                    initial=initial,approved=approved,received=deepcopy(approved),checks=checks,
                    historical=hist,current=hist.copy())
    def reject(label,final,path,change,reason):
        params=fixture(final)
        d=params
        for k in path[:-1]:d=d[k]
        if d[path[-1]]==change:raise ValueError('not a mutation')
        d[path[-1]]=change
        try:
            (entry.review_06 if final else entry.preview_06)(admin,desk,**params)
        except (entry.Block,desk.Hold,admin.Missing) as err:got=str(err)
        else:got='unexpected_accept'
        eq(label,got,reason)
    try:
        pair('C4122','C4123')
        sys.modules['prepare']=module('C3126','prepare')
        desk=module('C3127','desk')
        admin=module('C3324','admin_link')
        entry=module('C4120','entry29')
        result=entry.preview_06(admin,desk,**fixture(False))
        eq('A.preview',(result['kind'],result['primary'],result['backup'],result['interval_ns']),
           ('PC_LAYOUT_ONLY','evo','home',(111,125)))
        eq('A.home_evo',[(v['free'],v['writes'],v['pending'],v['extra']) for v in
           (result['volume_terms']['home'],result['volume_terms']['evo'])],
           [(204800000000,4608,900,68),(409600000000,1024,0,300)])
        reject('A.counter',False,['sample','rounds',1,'parents','home','sectors'],99,'counter')
        reject('A.floor',False,['sample','rounds',1,'parents','home','bavail'],48000000,'floor')
        reject('A.physical',False,['sample','rounds',1,'parents','evo','unambiguous'],False,'device_evidence')
        eq('B.C.D.complete',entry.review_06(admin,desk,**fixture(True)),'PC_REVIEW_ONLY')
        reject('B.cross',True,['sample','scope','seed'],20261007,'scope')
        reject('B.holder',True,['initial','custodian'],'fiction-other','initial_identity')
        reject('B.receiver',True,['received','recipient'],'fiction-other','recipient')
        reject('B.issuer',True,['checks','owner_checked'],False,'owner')
        reject('C.independent',True,['sample','origin'],'independent-fiction','independent_source')
        reject('C.spec',True,['received','runtime','versions','numpy'],'other','spec_runtime')
        reject('C.script',True,['received','pins','worker'],h('older'),'readback')
        reject('C.destination',True,['received','targets','destination'],'fiction/other','layout')
        reject('C.reselect',True,['sample','rounds',1,'parents','home','sectors'],101,'layout')
        reject('D.no_stat',True,['current'],None,'history_fields')
        reject('D.seconds',True,['current','mtime_s'],102,'history.mtime_s')
        reject('D.receipt',True,['checks','external_witness'],False,'lifetime')
        for k in pins:read(k)
        me()
        log('PC only. No on-site query, approval, deployment or issuance.')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('P06 pure linkage checks complete')
