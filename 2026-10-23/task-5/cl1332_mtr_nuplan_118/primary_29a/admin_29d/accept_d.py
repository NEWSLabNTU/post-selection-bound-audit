"""P06 29D, only assigned PC sources. No references followed."""
from pathlib import Path
import sys,hashlib,json,re
W=Path(__file__).resolve().parent
T=W.parents[2]
P=T/'cl1332_mtr_nuplan_118'
D=P/'exec/dev0607_gate26_pc01'
pins={
 "C3322": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
  "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
 ],
 "C3323": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
  "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C3324": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C3126": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "C3127": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "C4120": [
  "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
  "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
 ],
 "C4406": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json",
  "0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6"
 ],
 "C4407": [
  "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
  "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_d.txt').open('x',encoding='utf-8') as out:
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
    import traceback,types
    from copy import deepcopy
    pins.update(C4409=(str(W/'PLAN_P06_29D.md'),sys.argv[2]),C4410=(str(W/'CLAIMS_PLAN_P06_29D.txt'),sys.argv[3]))
    def raw(k):
        path,value=pins[k]
        b=(T/path).read_bytes()
        eq(k+' bytes',sha(b),value)
        return b
    def mod(k,name):
        m=types.ModuleType(name)
        m.__file__=str(T/pins[k][0])
        exec(compile(data[k],m.__file__,'exec'),m.__dict__)
        return m
    def h(s):return sha(('synthetic:'+s).encode())
    def canon(x):
        return sha((json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode())
    core=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
    recipient='MTR nuPlan 118 原岗'
    names='disks runtime_observed runtime_expected initial log_meta costs'.split()
    limits=names+['runtime_match','log_match','layout']
    def expected(*present,**extra):
        status=dict.fromkeys(limits)
        for k in present:status[k]='STRUCTURE_ONLY'
        status.update(extra)
        return dict(step='01_s06_f3',recipient=recipient,review=status)
    def positive(label,got,want):
        # Exact equality is checked, but never print unexpected values from an outward result.
        eq(label,got==want,True)
        log('expected and observed projection',json.dumps(want,sort_keys=True,ensure_ascii=False))
    def reject(label,call,why):
        try:call()
        except (ingress.Hold,admin.Missing,desk.Hold,entry.Block) as err:seen=str(err)
        else:seen='accepted'
        eq(label,seen,why)
    def fake_disk(parents,control):
        calls.append(('disks',parents==desk.PARENTS,control==spec['control']))
        def sample(kid,disk,dev,tick,blocks):
            return dict(resolved=parents[kid],directory=True,writable=True,searchable=True,st_dev=dev,
                        underlying=[disk],f_bavail=blocks,f_frsize=1000,write_sectors=tick)
        def point(ns,a,b):
            return dict(at_ns=ns,parents=dict(home=sample('home','fake-H',9,a,225000000),
                                              evo=sample('evo','fake-E',17,b,315000000)))
        return dict(control=control,control_dev=9,rounds=[point(5,12,3),point(10,14,8)])
    def mock_module(k):return dict(path='fake/'+k,real='fake/'+k,sha256=h(k))
    def runtime():
        mods=('numpy h5py scoring_entries access_io f3_inputs mtr_binding preconditions order_gate '
              'packing_gate registered_scores wfledger cl149_gate cl131 cl131.common cl131.scoring '
              'wfledger.scoring wfledger.storage wfledger.history wfledger.ledger wfledger.radii wfledger.packing')
        return dict(host='test-host',versions=dict(python='fake-p',numpy='fake-n',h5py='fake-h'),
                    python=dict(mock_module('python'),path=prep.PY),
                    modules={k:mock_module(k) for k in mods.split()})
    def fake_measure(bundle):
        calls.append(('software',bundle==spec['bundle']))
        return runtime()
    def make(k,b):
        return dict(kind=k,origin='test-'+k,scope=core.copy(),recipient=recipient,body=b)
    def independent(q):
        return dict(receipt=h('raw-'+q['kind']),projection=canon(q),origin=q['origin'],group='review-X')
    def invoke(keys,auth=True,change=None,absent=None):
        packets={k:deepcopy(all_packets[k]) for k in keys}
        authority=deepcopy(holder) if auth else None
        # A single change to synthetic source data precedes independent, repeatable projection.
        if change and change[0]=='packet':replace(packets,*change[1:])
        refs={k:independent(q) for k,q in packets.items() if k!=absent}
        if change and change[0]=='reference':replace(refs,*change[1:])
        if change and change[0]=='holder':replace(authority,*change[1:])
        return ingress.receive(admin,desk,entry,route,packets,refs,authority)
    def replace(obj,path,v):
        for key in path[:-1]:obj=obj[key]
        if obj[path[-1]]==v:raise AssertionError('no difference')
        obj[path[-1]]=v

    try:
        pair('C4409','C4410')
        data={k:raw(k) for k in list(pins)[:10]}
        prep=mod('C3126','prepare')
        sys.modules['prepare']=prep
        desk=mod('C3127','desk')
        admin=mod('C3324','admin_link')
        entry=mod('C4120','entry29')
        ingress=mod('C4407','receive06')
        # Original witness and .in files are bytes only. No station reader is provided.
        originals={Path(pins[k][0]).name:data[k] for k in list(pins)[:8]}
        route=ingress.bind(data['C4406'],originals)
        spec=json.loads(data['C3206'])['spec_template']
        pre=json.loads(data['C3323'])
        eq('D1.route',(route['channel']==pre['host_role'],route['first']==pre['first_on_host_if_authorized'],
                       route['interpreter']==prep.PY,route['parents']==prep.PARENTS),(True,True,True,True))
        calls=[]
        disk=ingress.source_part(route,'disks','test-disks',fake_disk)
        observed=ingress.source_part(route,'runtime_observed','test-runtime_observed',fake_measure)
        reject('D1.forbid',lambda:ingress.source_part(route,'initial','test-initial',fake_measure),'not_a_measurement')
        eq('D1.calls',calls,[('disks',True,True),('software',True)])
        head=dict(last=4,length=301,prefix=h('abc'))
        meta=dict(real='fictional-identity',dev=9,inode=60,length=301,writable=True)
        custody=dict(custodian='fiction-holder',pc_log_id='fiction-PC',pc_head=head.copy(),
                     station_head=head.copy(),station_log=meta.copy())
        holder=dict(recipient=recipient,custodian='fiction-holder',pc_log_id='fiction-PC',
                    origin='test-initial',evidence=h('appointment'),group='review-X')
        charges=[dict(obligation='test-two',dev=17,kind='promise',total=23,reflected=1),
                 dict(obligation='test-one',dev=9,kind='log',total=7,reflected=1)]
        all_packets=dict(disks=disk,runtime_observed=observed,runtime_expected=make('runtime_expected',runtime()),
                         initial=make('initial',custody),log_meta=make('log_meta',dict(meta,regular=True)),
                         costs=make('costs',dict(charges_complete=True,charges=charges)))
        disks=['disks']
        positive('D2.alone',invoke(disks,False),expected('disks'))
        reject('D2.device',lambda:invoke(disks,False,('packet',
               ['disks','body','rounds',0,'parents','evo','underlying'],['fake-H'])),'topology')
        reject('D2.reference',lambda:invoke(disks,False,('reference',['disks','projection'],h('different'))),'binding')
        env=['runtime_observed','runtime_expected']
        positive('D3.observed',invoke(env,False,absent='runtime_expected'),expected('runtime_observed'))
        positive('D3.expected',invoke(env[1:],False),expected('runtime_expected'))
        positive('D3.pair',invoke(env,False),expected(*env,runtime_match='PAIR_ONLY'))
        reject('D3.receipt',lambda:invoke(env,False,('reference',
               ['runtime_expected','receipt'],h('raw-runtime_observed'))),'same_receipt')
        reject('D3.source',lambda:invoke(env,False,('packet',
               ['runtime_expected','origin'],'test-runtime_observed')),'independent_source')
        reject('D3.module',lambda:invoke(env,False,('packet',
               ['runtime_observed','body','modules','cl131.common','sha256'],h('other'))),'runtime_difference')
        init=['initial']
        positive('D4.missing',invoke(init,False),expected())
        positive('D4.initial',invoke(init),expected('initial'))
        reject('D4.holder',lambda:invoke(init,True,('holder',['custodian'],recipient)),'holder')
        reject('D4.receiver',lambda:invoke(init,True,('packet',['initial','recipient'],'fiction-holder')),'route')
        reject('D4.prefix',lambda:invoke(init,True,('packet',
               ['initial','body','station_head','prefix'],h('different'))),'heads')
        costs=['disks','initial','log_meta','costs']
        positive('D5.incomplete',invoke(costs,absent='costs'),expected(*costs[:-1],log_match='PAIR_ONLY'))
        layout=dict(kind='PC_LAYOUT_ONLY',primary='home',backup='evo')
        positive('D5.no_env',invoke(costs),expected(*costs,log_match='PAIR_ONLY',layout=layout))
        positive('D5.all',invoke(names),expected(*names,log_match='PAIR_ONLY',runtime_match='PAIR_ONLY',layout=layout))
        reject('D5.inode',lambda:invoke(costs,True,('packet',['log_meta','body','inode'],61)),'file_identity')
        reject('D5.group',lambda:invoke(costs,True,('reference',['costs','group'],'review-Y')),'layout_group')
        for key in pins:raw(key)
        me()
        log('PC synthetic 29D only. No original test rerun, no access or authorization.')
    except BaseException:
        traceback.print_exc(file=out)
        raise
print('P06 29D synthetic receipt')
