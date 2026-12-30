"""Frozen once-only check for the 29N offline assembly. Never imports field sources."""
import ast
import copy
from hashlib import sha256
import json
from pathlib import Path
import re, sys
from intake_n import here, root, checked, eq, receipt

ME, PLAN, TICKET = sys.argv[1:]
guard = {Path(__file__):ME, here/'intake_n.py':'5b018d6352f2224c00919d893e139ca1ac7924fe80193abc251ad828ac1d2f77',
         here/'assemble_n.py':'a359490b7cd8dce40c015a1177b779c1e737c931a232ee2c02b5ce4cdeb1af3a',here/'PLAN_08_29N.md':PLAN,
         here/'CLAIMS_PLAN_08_29N.txt':TICKET}
for p,h in guard.items():
    checked(p,h)
receipt((here/'CLAIMS_PLAN_08_29N.txt').read_bytes(),PLAN)
from assemble_n import PINS, PAIRS, build, constants, NEEDS

eq('fixed IDs',sorted(PINS),list(range(1,45)))
raw={k:checked(root/name,h) for k,(name,h) in PINS.items()}
for k,rec in PAIRS.items():
    print('pair',k,rec)
    receipt(raw[rec],PINS[k][1])
src={k:v.decode('utf-8-sig') for k,v in raw.items()}
def line(i,n):
    return src[i].splitlines()[n-1]
def cite(i,c):
    items=[row for row in src[i].splitlines() if row.startswith(c+' | ')]
    eq(f'C{i} unique {c}',len(items),1)
    return items[0]
def has(i,name):
    eq(f'interface C{i} {name}',name in src[i],True)
def same(key,a,b):
    eq(key+' equal',a==b,True)
def hd(key,x):
    eq(key+' SHA-256',bool(re.fullmatch('[0-9a-f]{64}',x)),True)
def json_key(row,field):
    return re.search('"'+field+'": "([a-f0-9]{64})"',row).group(1)
def amount(row,field):
    return int(re.search('"'+field+'": ([0-9]+)',row).group(1))
def pick(obj,path):
    for key in path.split('.'):
        obj=obj[key]
    return obj
def digest(i):
    return PINS[i][1]
def dline(n):
    return line(30,n).split()[0]

# The only inputs to the joins are the exact administrative documents above.
for i,tokens in {17:['identities_sha256','groups','backup'],18:['registration_sha256','PLAN_SHA'],
                 19:['window_ordinals','input_window_set_sha256','code_sha256','order_sha256',
                     'raw_sha256','informative','if not scoring:',"'disposition'"],
                 20:['cl788-packing-disposition-v1','differences_sha256','cause_resolved'],
                 21:['cl1332-order-investigation-v1','judgement_sha256','geometry_sha256',
                     'forward_sha256','cause_sha256','cause_resolved'],
                 22:['a1','matched','scene_manifest','eligibility'],
                 35:['RANK_BOUND'],36:["b10['status'] == 'pass'"]}.items():
    for token in tokens: has(i,token)
c=constants(src[29],('SEED','GATE','SCORE','ORDER','PACKING','BASE','EXTRA'))
eq('adapter identity',(c['SEED'],c['GATE'],c['SCORE']),(20261008,'minimum_usability_gate','scoring'))
base=['formal','RANK','B10','order_investigation','order_owner','order_ruling']
extra=['F3','certificate/INDEX.json','packing/DIFFERENCES.jsonl','packing/receipt',
       'packing_investigation','packing_owner','packing_ruling','disposition']
eq('f3 parents',list(c['BASE']),base)
eq('score additions',list(c['EXTRA']),extra)
eq('08 decision digest in owner words',line(15,7).strip()==digest(6),True)
eq('scope of words','判定和评分仍各自报我' in line(15,3),True)
for kind,idx,n,field in [('ORDER',24,37,'decision'),('PACKING',25,41,'comparison')]:
    excerpt=json.loads(src[idx])
    same(kind+' adapter pin',digest(idx),c[kind])
    eq(kind+' seed, split, line, state',[excerpt[x] for x in ('seed','split','line','state')],
       [20261008,'dev',n,'PC_ONLY_INCOMPLETE'])
    eq(kind+' authorities',excerpt['authority'],{'minimum_usability_gate':None,'scoring':None})
    same(kind+' user message',excerpt['owner_message'],line(15,1))
    same(kind+' adjacent decision receipt',excerpt['receipt']['sha256'],digest(13))
    for r in ('OWNER','RULING'):
        sub=excerpt[kind+'_'+r]
        eq(kind+' '+r,sub[field],'include')
        for role,num in [('words',15),('judgement',6),('record',23)]:
            same(kind+' '+r+' '+role,sub['signed'][role]['sha256'],digest(num))
    eq(kind+' original words',excerpt[kind+'_RULING']['rationale']==line(6,n)[2:],True)
    eq(kind+' no reviewer',excerpt[kind+'_RULING']['reviewer'],None)
irow=cite(37,'C2905')
d=json.JSONDecoder().raw_decode(irow.split('COMPLETE ',1)[1])[0]
eq('I01 completion fields',(d['stage'],d['seed'],d['rc']),('I01',20261008,0))
for name in ['sha','rank_sha','ties_sha','cache','list_sha','inputs_receipt','windows','checkpoint_sha256']:
    hd('C37 '+name,d[name])
same('I01 two-way completion','complete.json observed '+d['sha']+' expected '+d['sha'] in cite(37,'C2908'),True)
eq('distinct indexes',d['indices']['formal']!=d['indices']['certificate'],True)
r7=cite(14,'C07')
same('checkpoint readback',json_key(r7,'checkpoint_sha256'),dline(10))
same('checkpoint I01',d['checkpoint_sha256'],dline(10))
same('checkpoint designation',dline(10) in cite(31,'C50'),True)
eq('basis preserved','completion of epoch 40' in cite(31,'C49'),True)
eq('window support',d['n_windows'],amount(r7,'windows'))
eq('actions readback',d['actions'],amount(r7,'actions'))
eq('production paired readback','exactly 2' in r7,True)
for j,role in enumerate(('formal','certificate')):
    start=2+j*4
    row=cite(14,'C0'+str(5+j))
    eq(role+' passed original readback',all(x in row for x in
       ('"job": "prod_'+role+'_s08"','"complete": true','"missing": 0','"labels_read": false')),True)
    eq(role+' action support',amount(row,'actions'),d['actions'])
    same(role+' manifest',json_key(row,'ledger_jsonl_sha256'),dline(start))
    same(role+' I01 ledger',d['ledgers'][role],dline(start))
    same(role+' I01 header',d['headers'][role],dline(start+1))
    same(role+' job',json_key(row,'job_sha256'),dline(start+2))
    for source,txt in [('original release',cite(16,'C0'+str(2+j))),
                       ('production',cite(14,'C'+str(45+j))),('page',line(31,12+j))]:
        same(role+' '+source,dline(start+2) in txt,True)
    hd(role+' producer program',dline(start+3))
    hd(role+' index',d['indices'][role])
    eq(role+' index and manifest differ',d['indices'][role]!=dline(start),True)
eq('B01 formal issuance boundary','未到 RANK_BOUND' in line(34,48) and 'over_line' in cite(34,'C2919'),True)
eq('P01 on paired indices','hold' in line(34,42) and str(d['actions']) in line(34,42),True)
eq('rank support in published order','S0、删除、替换' in line(37,24),True)
rank_n=list(map(int,re.findall(r'\d+',line(37,24).split('分别为 ')[1].split('，')[0])))
eq('rank by kind cardinality',len(rank_n),3)
eq('rank support closes',sum(rank_n),d['actions'])
eq('rank S0 support',rank_n[0],d['n_windows'])
flags={'N1':True,'N2':True,'N3':True,'N4':True,'D1':True,'D2':False,'D3':False,'D4':True}
for k,v in flags.items():
    eq('ruling source '+k,'"'+k+'": '+json.dumps(v) in cite(6,'C06' if k[0]=='N' else 'C13'),True)

# An independent projection from the report rows and the original interface.
# A positive means that an incomplete administrative manifest is faithful.
common={'format':'dev08-pc-evidence-only-29n','split':'dev','executable':False,'serial':None,
        'signed_request':None,'expected_binding':dict(seed=20261008,checkpoint_sha256=dline(10),
          formal_sha256=d['indices']['formal'],cache_sha256=d['cache'],input_window_set_sha256=None,code_sha256=None),
        'cache.index_sha256':d['cache'],'cache.live_reference':None,'production_support.windows':amount(r7,'windows'),
        'production_support.actions':amount(r7,'actions'),
        'production_support.by_kind':dict(zip(['S0','delete','replace'],rank_n)),
        'anchor.I01_complete_sha256':d['sha'],'anchor.inputs_receipt_sha256':d['inputs_receipt'],
        'anchor.list_sha_as_recorded':d['list_sha'],'anchor.windows_as_recorded':d['windows'],
        'RANK.reconstruction_sha256':d['rank_sha'],'RANK.ties_sha256':d['ties_sha'],
        'RANK.receipt_sha256':None,'RANK.required_status':'pass','B10.observed':'over_line',
        'B10.issuance_reached':False,'B10.receipt_sha256':None,'B10.raw_sha256':None,
        'B10.order_sha256':None,'B10.informative':None,'order.flags':flags,
        'registry.checkpoint_basis':'use the checkpoint at completion of epoch 40 of its predesignated run',
        'registry.registration_sha256':None,'registry.live_package_sha256':None,'A1.matched_count':None,
        'A1.identities_sha256':None,'A1.a1_ref':None,'A1.groups_ref':None,'A1.f3_inputs_ref':None,'A1.rehearsal_allowed':False}
def rule(i,n):
    return dict(excerpt_sha256=digest(i),owner_source_sha256=digest(15),words_record_sha256=digest(23),
                decision_source_sha256=digest(6),reviewed_text_sha256=digest(13),source_line=n,
                signed_disposition='include',original_words_sha256=sha256(line(6,n)[2:].encode()).hexdigest(),
                reviewer=None,live_owner_ref=None,investigation_ref=None,ruling_ref=None)
def book(role,start):
    return dict(index_sha256=d['indices'][role],ledger_jsonl_sha256=dline(start),
                header_sha256=dline(start+1),production_job_sha256=dline(start+2),
                production_program_sha256=dline(start+3),live_reference=None)
common['formal']=book('formal',2)
common['order.citation']=rule(24,37)
targets={}
items={}
for stage in ['f3','score']:
    score=stage=='score'
    m=build(src,stage)
    target=dict(common)
    need=['C1','C2','C3','C4','C5','G1']+(['S1','S2','S3','S4'] if score else [])+['R1']
    target.update(stage=stage,purpose='scoring' if score else 'minimum_usability_gate',
                  authorities=dict.fromkeys(['minimum_usability_gate']+(['scoring'] if score else [])),
                  unfilled_parents=dict.fromkeys(base+(extra if score else [])),need_ids=need)
    if score:
        target.update({'F3':dict(accepted_ref=None,original_authority_ref=None),
                       'certificate':book('certificate',6),'packing.observed':'hold',
                       'packing.certificate_role':'comparison_only','packing.historical_compare_sha256':dline(25),
                       'packing.historical_cause_sha256':dline(13),'packing.citation':rule(25,41),
                       'packing.receipt_sha256':None,'packing.differences_sha256':None,'packing.disposition_ref':None})
    else:
        eq('f3 no score-only section',set(m).intersection({'certificate','F3','packing'}),set())
    eq(stage+' schema fields',sorted(m),sorted({p.split('.')[0] for p in target}|{'mapping','references'}))
    for key,want in target.items():
        same(stage+' '+key,pick(m,key),want)
    for key,ref in m['references'].items():
        same(stage+' source '+key,[ref['source'],ref['document_sha256']],PINS[int(key)])
    eq(stage+' stage-specific citation',('25' in m['references'],'20' in m['references']),(score,score))
    items[stage]=m
    targets[stage]=target
    print(stage,'independent fields',len(target),'references',len(m['references']))
eq('requests one each',[row[0] for row in NEEDS],targets['score']['need_ids'])
eq('request width, issuer and location',all(len(row)==6 and all(x and not set(x)&set('\t\n\r') for x in row) for row in NEEDS),True)

def differences(item,stage):
    return [k for k,v in targets[stage].items() if pick(item,k)!=v]
cases=[
 ('f3','formal.index_sha256',dline(2),'formal'),
 ('score','certificate.index_sha256',d['indices']['formal'],'certificate'),
 ('f3','expected_binding.cache_sha256',d['inputs_receipt'],'expected_binding'),
 ('f3','expected_binding.input_window_set_sha256',d['windows'],'expected_binding'),
 ('f3','production_support.actions',d['actions']+1,'production_support.actions'),
 ('f3','RANK.receipt_sha256',d['rank_sha'],'RANK.receipt_sha256'),
 ('f3','B10.observed','pass','B10.observed'),
 ('f3','order.flags.D2',True,'order.flags'),
 ('f3','order.citation.excerpt_sha256',digest(25),'order.citation'),
 ('f3','registry.registration_sha256',digest(31),'registry.registration_sha256'),
 ('f3','A1.matched_count',d['n_windows'],'A1.matched_count'),
 ('f3','unfilled_parents.F3',None,'unfilled_parents'),
 ('score','packing.disposition_ref','synthetic-excerpt','packing.disposition_ref'),
 ('score','F3.accepted_ref','synthetic-cross-seed','F3'),
 ('score','authorities.scoring','synthetic-placeholder','authorities'),
 ('score','need_ids',targets['f3']['need_ids'],'need_ids')]
for stage,item in items.items():
    eq(stage+' positive',differences(item,stage),[])
for num,(stage,path,replace,rejected) in enumerate(cases,1):
    fixture=copy.deepcopy(items[stage])
    branch=fixture
    names=path.split('.')
    for name in names[:-1]:
        branch=branch[name]
    branch[names[-1]]=replace
    eq(f'only field {num} {stage}.{path}',differences(fixture,stage),[rejected])
outputs={('PC_'+s.upper()+'_08.json'):json.dumps(item,sort_keys=True,indent=2,ensure_ascii=False)+'\n'
         for s,item in items.items()}
outputs['GAPS_08.tsv']='id\tstage\tissuer\tgap\trequest\tsource\n'+''.join('\t'.join(row)+'\n' for row in NEEDS)
for name in outputs:
    eq(name+' new',(here/name).exists(),False)
for name,data in outputs.items():
    b=data.encode('utf-8')
    with (here/name).open('xb') as f:
        f.write(b)
    read=checked(here/name,sha256(b).hexdigest())
    same(name+' full readback',read,b)
    if name.endswith('.json'):
        key=name.split('_')[1].lower()
        eq(name+' semantic readback',differences(json.loads(read),key),[])
    else:
        same(name+' rows',[tuple(r.split('\t')) for r in read.decode().splitlines()[1:]],NEEDS)
for p,h in guard.items():
    checked(p,h)
for k,(name,h) in PINS.items():
    same('C'+str(k)+' unchanged',sha256((root/name).read_bytes()).hexdigest(),h)
print('29N PC PASS',len(items),'projections',len(cases),'negative cases',len(NEEDS),'requests')
