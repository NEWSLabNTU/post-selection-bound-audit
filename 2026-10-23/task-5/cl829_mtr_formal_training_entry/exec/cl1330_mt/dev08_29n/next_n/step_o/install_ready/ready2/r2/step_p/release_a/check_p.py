from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import ast
import copy
import hashlib
import runpy
from types import ModuleType,SimpleNamespace as NS
pins={"201":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py","971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"],"304":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\join_once.py","ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"],"310":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json","7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"520":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\software_p.py","35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"],"521":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\support_p.py","56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"],"7073":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\CLAIMS_SIGNATURE_A_NUPLAN_2.txt","bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"]}
self_check()
data={int(i):read(i) for i in pins}
sys.path.insert(0,str(here))
import software_p as sw
import support_p as st
from software_p import canon, h, load
join=runpy.run_path(pins['304'][0])
meta_source=ast.parse(data[201])
meta_env={'hashlib':hashlib}
keep=[n for n in meta_source.body if isinstance(n,ast.FunctionDef) and n.name in ('require','metadata_only')]
eq('metadata functions',sorted(n.name for n in keep),['metadata_only','require'])
exec(compile(ast.Module(body=keep,type_ignores=[]),'C201:metadata_only','exec'),meta_env)
def v(label):return sha(label.encode())
def check(name,fn,message):
    try:
        fn()
    except ValueError as e:
        actual=str(e)
    else:
        actual='ACCEPT'
    eq('CASE '+name,actual,message)
    checked.append(name)
checked=[]
def substitute(d,k,v):
    return {**d,k:v}


# Controlled synthetic publisher and site. Neither the old observation nor any actual gate is loaded.
gate=b'import math\n# generated fixture, never executed\n'
attempt=v('fixture-attempt')
publisher=dict(origin='INDEPENDENT_CURRENT_RELEASE',module='cl149_gate',file='cl149_gate.py',
               scope='SOFTWARE_ONLY_NO_DATA',cl131_manifest=sw.MANIFEST,sha256=h(gate),
               size=len(gate))
# Python versions can represent empty fields differently. Use the syntax tree of the fixture itself.
publisher['imports']=[ast.dump(ast.parse('import math').body[0],include_attributes=False)]
issuer=canon(publisher)
def mapping(libraries):
    files={n:sw.item(n,s) for n,s in libraries.items()}
    files['cl149_gate']=sw.item('cl149_gate',h(gate))
    return dict(release=h(issuer),host=sw.HOST,seed=20261006,attempt=attempt,scope=sw.ROLE,files=files,
                imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True)
site=mapping(sw.SOURCES)
def bind(source=gate,m=site,iss=issuer):
    return sw.bind(source,iss,h(iss),canon(m),h(canon(m)),attempt=attempt,seed=20261006)
bound=bind()
eq('CASE P1 outside reference',(bound['authorization'],bound['history'],len(bound['companion'])),
   (False,'UNVERIFIED',5))
check('P1-source',lambda:bind(gate+b' '),'release bytes')
check('P1-origin',lambda:bind(iss=canon(substitute(publisher,'origin','OBSERVED'))),'issuer role')
bad=copy.deepcopy(site)
bad['files']['cl131.ledger']['real']+='.other'
check('P2-realpath',lambda:bind(m=bad),'installed mapping')
check('P2-review',lambda:bind(m=substitute(site,'imports_reviewed_before_entry',False)),'dependencies')
env=dict(scope=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate'),
    runtime=dict(host=sw.HOST,modules=bound['core']),alias='fixture',native={})
deploy=h(canon(env)+b'\n')
ref=dict(env,documents=dict(gate_source=h(gate)),deployment=deploy,
         imports=dict(binding=deploy,reviewed_before_entry=True,scope=sw.ROLE))
docs=dict(gate_source=gate)
eq('CASE P2 bridge',sw.link_current(bound,ref,docs),deploy)
badref=copy.deepcopy(ref)
badref['runtime']['modules']['cl131.ledger']=bound['companion']['cl131.ledger']
check('P2-extra',lambda:sw.link_current(bound,badref,docs),'fixed map')


def mock_exec(difference=''):
    # Substitute source bytes for the in-memory event comparator only.
    raw={k:('fixture_'+str(n)+'=0\n').encode('ascii') for n,k in enumerate(sw.CORE+sw.CHILD)}
    locks={k:h(b) for k,b in raw.items()}
    sm=canon(mapping(locks))
    files=sw.release_parts(gate,issuer,h(issuer),sm,h(sm),attempt=attempt,seed=20261006,libraries=locks)
    evidence=dict(bound,core={k:files[k] for k in sw.CORE+('cl149_gate',)},
                  companion={k:files[k] for k in sw.CHILD},site=h(sm))
    raw['cl149_gate']=gate
    buf={files[k]['path']:b for k,b in raw.items()}
    table={}
    p=NS(identity=lambda:(1,2,sw.HOST,'fake','3.10.0'),interpreter=NS(modules=table),
         source=lambda path:buf[path], real=lambda path:path)
    if difference=='pre':buf[sw.GATE]+=b' '
    witness=sw.LoadWitness(evidence,p,attempt)
    for k,b in raw.items():
        name=files[k]['path']
        mod=table[k]=ModuleType(k)
        mod.__file__=name
        mod.__spec__=NS(origin=name,name=k)
        if difference=='exec' and k=='cl149_gate':b=b'x=1\n'
        witness.observe(compile(b,name,'exec',dont_inherit=True))
    f=lambda:None
    table['cl131.common'].canonical_json=table['cl131.common'].check_split=f
    table['cl131.scoring'].H5Truth=f
    g=table['cl149_gate']
    g.CB=table['cl131.cache_build']
    g.NR=table['cl131.native_rows']
    g.CB.read_manifest=g.NR.load_scene_bytes=g.NR.unpickle_scene=f
    for name in sw.SLOTS:setattr(g,name,f)
    table['access_io']=NS(H5Truth=f,check_split=f)
    table['__main__']=NS(gate=g)
    table['f3_inputs']=NS(gate=g,canonical_json=f)
    if difference=='alias':table['f3_inputs'].gate=object()
    if difference=='post':buf[sw.GATE]+=b' '
    if difference=='object':table['cl131.ledger']=ModuleType('cl131.ledger')
    return witness.finish(attempt)
m=mock_exec()
eq('CASE P3 same process',(len(m['observed']),m['authorization']),(9,False))
for field,reason in [('pre','before bytes'),('post','after bytes'),('exec','exec version'),
                     ('alias','gate alias'),('object','object')]:
    check('P3-'+field,lambda:mock_exec(field),reason)

# Completely fictitious two-window, one-match metadata fixture.
# Exercise the same previous consumer on the administrative projection only.
doc=data[501].decode('utf-8-sig')
def claim(n):return next(l.rsplit(' | ',1)[-1] for l in doc.splitlines() if l.startswith('C%d | sha | '%n))
identity=dict(text=claim(7061),record=claim(7072),receipt=sha(data[7073]),order=sha(data[501]))
eq('CASE P4 signed carrier',st.signature(identity),dict(text=join['TEXT'],scope=join['SCOPE'],
       record=claim(7072),declaration=claim(7072),complete=True))
check('P4-text',lambda:st.signature(substitute(identity,'text',identity['record'])),'signature origin')
check('P4-receipt',lambda:st.signature(substitute(identity,'receipt',v('receipt1'))),'signature origin')
check('P4-record',lambda:st.signature(substitute(identity,'record',claim(7062))),'signature origin')
def mkrow(i):
    k=dict(recording_id='fixture'+str(i),anchor_us=i,center_id='c'+str(i))
    return dict(window_id=h(canon(k)),key=k,vehicle_day='sample-day')
rows=[mkrow(1),mkrow(2)]
r1,r2=rows
ids=[r1['window_id'],r2['window_id']]
want_order=canon([min(ids),max(ids)])
index_order=sorted(rows,key=lambda r:r['window_id'],reverse=True)
cache=canon(dict(windows=rows))
header=canon(dict(packing='formal',cache_sha256=h(cache),model=dict(seed=20261008,checkpoint_sha256=v('ck'))))
index=canon(dict(header_sha256=h(header),windows=index_order))
t=dict(seed=20261008,split='dev',purpose='minimum_usability_gate',formal_count=2,checkpoint=v('ck'),
       formal_index=h(index),cache_index=h(cache))
code={k:v(k) for k in st.CODE}
windows=[dict(recording_id='fixture'+str(i),actual_anchor_timestamp_us=i,
              vehicle_day='sample-day',model_timestamps_sha256=v('time'+str(i))) for i in [1,2]]
meta_id=h(canon([['fixture1',1]]))
orig=NS(windows=windows,matched={'fixture1':'sample-day'},metadata_only=meta_env['metadata_only'],
        canonical_json=lambda rows:canon(rows).decode(),gate=NS(split_vehicle_day=lambda d:tuple(d.split('-')),
        identity=lambda row:(row['recording_id'],row['actual_anchor_timestamp_us'])))
manifest=canon(dict(scenes=[dict(recording_id='fixture'+str(i),actual_anchor_timestamp_us=i,scenario_id=i)
                            for i in [1,2]]))
prov=b''.join(canon(dict(scenario_id=i,center_objects_id='c'+str(i),group_name='group'+str(i)))+b'\n'
              for i in [1,2])
groups=canon({ids[0]:'group1',ids[1]:'group2'})+b'\n'
files={k:['fixture/'+k,v(k)] for k in st.FIVE}
files['scene_manifest'][1]=h(manifest)
raw=dict(cache=cache,header=header,index=index,scene_manifest=manifest,provenance=prov,groups=groups,
         a1=canon(dict(identities_sha256=meta_id)),f3_inputs=canon(dict(a1=meta_id,files=files)))
req=dict(split='dev',formal=dict(sha256=h(index)),identities_sha256=meta_id,
         **{k:dict(sha256=h(raw[k])) for k in ('f3_inputs','a1','groups')})
raw['request']=canon(req)
versions={**{k:h(raw[k]) for k in ('f3_inputs','a1','groups')},**{k:p[1] for k,p in files.items()}}
def issue(k,**kw):
    return dict(st.common(t),role=k,basis=v(k+'-origin'),rehearsal_list=False,**kw)
parts=dict(ordinal=issue('ordinal',reference=h(want_order),code=code,cache_index=h(cache)),
           a1=issue('a1',versions=versions,identities=meta_id),
           groups=issue('groups',provenance=h(prov),groups=h(groups),manifest=h(manifest)),
           count=issue('count',registered_count=1,a1=h(raw['a1']),identities=meta_id))
x=join['contact'](data[310],st.CONTACT)
# Private fixture copy only. Never persist the synthetic target or pass it to the production entry.
x['development']=dict(target=t,code=code)
d=x['deployment']
observed=dict(request=h(raw['request']),code=code,registration=join['TEXT'],
              files=files,members=d['members'],package=d['archive'])
def joined(changed=None,measurement=observed):
    p=copy.deepcopy(parts)
    if changed:
        role,k,new=changed
        p[role][k]=new
    packet={k:canon(item) for k,item in p.items()}
    outside={k:h(buf) for k,buf in packet.items()}
    decision=dict(contact=st.CONTACT,identity=identity,request=observed['request'],release=v('approval'),
                  tree=d['tree'],origins=outside)
    result=st._join(x,identity,packet,outside,decision,raw,measurement,orig)
    prior=join['project'](x,load(result['source_bytes']),load(result['live_bytes']),observed['request'])
    return prior,result
prior,res=joined()
eq('CASE P5 sorted UTF8',prior['ordinal_reference'],h(want_order))
eq('CASE P6 identifiers',load(res['live_bytes'])['identities'],dict(a1=meta_id,s03=meta_id,request=meta_id))
eq('CASE P7 original group bytes',load(res['live_bytes'])['groups']['reconstructed'],h(groups))
eq('CASE P8 independent registration',(prior['source']['C5']['registered_count'],
   prior['source']['C5']['formal_count'],res['authorization']),(1,2,False))
eq('CASE P9 immutable consumer shape',sorted(prior),['measured','ordinal_reference','source'])
for name,field,bad,reason in [
 ('ordinal','reference',h(canon(list(reversed(load(want_order))))),'normalized ordinal'),
 ('a1','seed',20261007,'a1 scope'),('a1','identities',v('other'),'identities'),
 ('a1','rehearsal_list',True,'a1 scope'),('groups','provenance',v('other'),'group versions'),
 ('count','registered_count',2,'metadata count'),('count','registered_count',True,'independent count'),
 ('count','a1',v('other'),'count basis')]:
    check(name+'-'+field+'-'+str(type(bad).__name__),lambda:joined((name,field,bad)),reason)
wrong_obs=copy.deepcopy(observed)
wrong_obs['files']['matched'][1]=v('changed')
check('P6-matched',lambda:joined(measurement=wrong_obs),'input matched')
badgroup=canon({ids[0]:'group1'})
group_case=substitute(parts['groups'],'groups',h(badgroup))
a_case=substitute(parts['a1'],'versions',substitute(versions,'groups',h(badgroup)))
check('P7-missing',lambda:st.group_map(NS(windows=rows),manifest,prov,badgroup,group_case,a_case),
      'reconstructed groups')
check('P9-scope',lambda:joined(measurement=substitute(observed,'request',v('different'))),'outside binding')
check('P9-external',lambda:st.prepare(data[310],identity,{}, {},b'{}',v('not the decision'),raw,observed,orig),'outside decision')
eq('cases rejected as planned',len(checked),25)
for i in (520,521,201,304,310):
    read(i)
self_check()
print('RESULT: PASS')
