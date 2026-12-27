"""PC only. Metadata, resource arithmetic and fictitious endpoints. No reader import or launch."""
import sys,shutil,tempfile,hashlib,ast,json
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import make_dataclass
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import site_entry as host,site_custody as cust,site_resources as cap
from site_custody import SEEDS,pack,sha,parse,need
pins=['883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9',
      cust.BUCKET,'72f6f224b60db23b4ae3908709de943481d2dd1af468cf8b4a0e4e335bce0dda']

def reject(fn):
    try:fn()
    except (ValueError,FileExistsError):return
    raise AssertionError('negative not rejected')

def output(root,plan):
    by={s:set(('physical','fold','views','sign','arms','native','draw')) for s in SEEDS}
    joint={'pool','failed','report'}
    events=[((0,'P2',4,0),s,x,'control_accepted','mutation_rejected','test',1)
            for s,ks in [*by.items(),('joint',joint)] for x in sorted(ks)]
    endpoints={'joint':dict(passing=SEEDS[:2],rows=24,W2_fault='rejected'),
               'seed only':dict(passing=SEEDS[:1],rows=8,W2_fault='not_separated')}
    p=NS(events=events,by_seed=by,detected=joint,endpoints=endpoints,
         cv_both=lambda:True,faults=lambda:True,finished=True)
    response=make_dataclass('Response',['U','W0','g11','g10','g01','g00'])
    rows={}
    for i,g in enumerate(plan):
        good=SEEDS[:i%4]
        c=dict(primary=dict(group=g,scope='E9',passing=good,training='pending_control',
                            primary_rows=8*(len(good)+int(len(good)>=2))),
               supplement=dict(status=('error','incomplete','complete','no_passing')[i%4]))
        rows[g]=dict(table_check=c,passing=good,views=6,choices={},moves={},retained={},
                     eligible={},matched_joint=False,cells={((SEEDS[0],),'F0-29'):response(*range(6))})
    s=dict(table_checks={g:r['table_check'] for g,r in rows.items()},training='pending_control',
           scope='E9',eligibility={g:r['passing'] for g,r in rows.items()},faults_by_seed=by,
           joint_faults=joint,directed_endpoints=endpoints,fault_events=tuple(events),release=False,
           zero_proven=False,diagnostics={},proof={},moves={},amplitudes={},joint_support=False)
    bad=dict(s,fault_events=tuple(events[:-1]))
    reject(lambda:cust.verify_output(rows,bad,p,plan))
    reject(lambda:cust.verify_output(rows,dict(s,joint_support=True),p,plan))
    reject(lambda:cust.verify_output(rows,dict(s,zero_proven=True),p,plan))
    changed=dict(rows)
    changed[plan[0]]=dict(rows[plan[0]],passing=SEEDS)
    reject(lambda:cust.verify_output(changed,s,p,plan))
    saved=events[-1]
    events[-1]=events[-2]
    reject(lambda:cust.verify_output(rows,dict(s,fault_events=tuple(events)),p,plan))
    events[-1]=saved
    f=root/'restricted/E9.json'
    sink=cust.Sink(f,'d'*64,'fixture','e'*64)
    h=sink.receive(rows,s,p,plan)
    need(sha(f.read_bytes())==h)
    z=parse(f.read_bytes())
    need(z['summary']==cust.coded(s) and z['rows']==cust.coded(rows))
    reject(lambda:cust.Sink(f,'d'*64,'fixture','e'*64))
    reject(lambda:sink.receive(rows,s,p,plan))
    reject(lambda:cust.coded(b'array'))
    print('restricted: 107 synthetic metadata rows, mixed eligibility, 4 supplemental states, 24 events. Rejects: 8')

def check(root,src):
    code=root/'code'
    shutil.copytree(src,code)
    for n in ('site_entry.py','site_resources.py','site_custody.py'):
        shutil.copyfile(here/n,code/n)
    m={p.relative_to(code).as_posix():sha(p.read_bytes()) for p in code.rglob('*') if p.is_file() and p.name!='FILES.json'}
    need(len(m)==98)
    for k in m:
        if k.endswith('.py'):ast.parse((code/k).read_bytes())
    need(m['code.json']=='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e')
    inner=parse((code/'code.json').read_bytes())
    need(len(inner)==63 and all(m['tree/'+k]==v for k,v in inner.items()))
    need(m[cust.ENTRY+'/train_refs.json']==parse((code/'s5_source_pins.json').read_bytes())['support']['train_sha'])
    raw=pack(m)+b'\n'
    (code/'FILES.json').write_bytes(raw)
    need(cust.inventory(code,sha(raw),pins)==m)
    reject(lambda:cust.inventory(code,sha(raw),['0'*64,*pins[1:]]))
    need(len(cust.inputs((code/'s5_source_pins.json').read_bytes()))==10)
    pin=host.first_pin(code,'0'*64)
    need(pin=='2b27982a348f51adf565c3642ceee20d028e1ad333bb04dd073483265d0c0e66')
    need(pin!=host.first_pin(code,'1'*64))
    print('inventory: 98, code.json: 63, named paths: 10, first_pin:',pin)
    sys.path.insert(0,str(code))
    import parent,admission,bridge,first_bucket
    need([parent.FIRST,parent.BUCKETS,parent.READER]==pins)
    rows=[dict(role=r,status='released',cap=0,envelope=r) for r in ('K6','T1','WF','a02')]
    rows[0].update(status='running',pid=71,tick=31,cap=15)
    rows[1].update(status='outstanding',cap=18,envelope='K6')
    rows[3].update(status='outstanding',cap=7)
    pol=dict(boot='fixture',priority_until_ns=100,protected_cpus=[3],protected_cores=1,
             idle_margin=1,disk_bytes=1,inodes=1,reservations=rows)
    saved=cap.status
    try:
        cap.status=lambda pid:(31,21,9,True)
        claims=admission.growth(cap.reserved(rows,admission.Reservation))
        need(first_bucket.headroom(100,claims)==(84,{'ext.K6':9,'ext.a02':7}))
        cap.status=lambda pid:(32,21,9,True)
        reject(lambda:cap.reserved(rows,admission.Reservation))
    finally:cap.status=saved
    scope=dict(site='S5',scope='E9',host='241',entropy=125705,groups=107,model='NDPNet',
               training='pending_control',mode='integrated',pins=pins,resources=pol,
               package_sha256=sha(raw),owner_sha256='f'*64)
    context=admission.identity(scope)
    t=parent.Ticket(context,'E9-fixture',(1,2),2,1e-6,100,1,1000,99,2,5,host.first_pin(code,context))
    host.policy(t,pol)
    reject(lambda:host.policy(t,dict(pol,protected_cpus=[2])))
    reject(lambda:host.policy(t,dict(pol,priority_until_ns=98)))
    admin=root/'admin'
    admin.mkdir()
    (root/'restricted').mkdir()
    grant=pack(dict(root=str(admin),scope=scope,ticket=host.asdict(t)))
    (root/'grant.json').write_bytes(grant)
    b=host.Binding(root,sha(grant),sha(raw))
    pre=admission.Admission(b,None,b.release())
    call=lambda:pre.precheck(t,admin,bridge.Provider(b),tuple(pins))
    need(call())
    reject(lambda:host.Binding(root,'a'*64,sha(raw)).release())
    print('mock precheck: metadata only, context, headroom and exclusive root')
    fields=[x.split('\t')[2:6] for x in (code/'retained107/GROUPS_CL1318.tsv').read_text().splitlines()[1:]]
    plan=sorted([(int(j),a,int(k),int(v)) for j,a,k,v in fields],key=lambda g:(g[0] or 20,g[3],g[1],g[2]))
    output(root,plan)
    reject(call)
    print('PASS: no host call, reader import, attempt, model or data')

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=here,prefix='pc_') as tmp:
        p=Path(tmp)/'cl1330_ndp_s5_E9-fixture'
        p.mkdir()
        check(p,Path(sys.argv[1]).resolve())
