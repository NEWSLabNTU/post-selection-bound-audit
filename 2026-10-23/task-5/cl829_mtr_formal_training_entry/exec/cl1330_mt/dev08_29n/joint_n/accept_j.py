"""First and only local integration run. No reading of any actual manifest or remote object."""
import sys, json, copy, re
from hashlib import sha256
from pathlib import Path
from intake_j import here,root,pins,verified,receipt,eq

me,plan,plan_receipt=sys.argv[1:]
guards={Path(__file__):me,here/'PLAN_C125.md':plan,here/'CLAIMS_PLAN_C125.txt':plan_receipt,
        here/'intake_j.py':'b1add395eb279b0c22c9683e3f8c9ca0a401df0a6a80b64af06274889b61bf9a',here/'basis_j.py':'96656467878a1c7a9a61c6d1bbbcfa3928e29ab263002919a00d2992436a70b8',
        here/'joint08.py':'030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850'}
for p,h in guards.items():verified(p,h)
receipt((here/'CLAIMS_PLAN_C125.txt').read_bytes(),plan)
from basis_j import MORE,load
from joint08 import compare,describe,ASK
for idx,(p,h) in pins.items():
    verified(root/p,h)
basis=load()
eq('only C1 C2 C5',basis['linked_rows'],['C1','C2','C5'])
eq('no real release',[basis['field_authority'],basis['executable'],basis['C1']['approved_package'],
    basis['C1']['deployment_reference'],basis['C1']['required_module_exports']['PLAN_SHA'],
    basis['C2']['normalized_version_local'],basis['C2']['live_mapping'],
    basis['C5']['registered_matches'],basis['C5']['checked_group_keys']],[None,False]+[None]*7)
basis['comparison']=describe(basis)
for k in ('C1','C2','C5'):
    eq('original scope has no supplemental receipt '+k,basis['comparison'][k]['status'],'unverified')
eq('one short request each',[r[0] for r in ASK],['C1','C2','C5'])
eq('all request rows scalar',all(len(r)==3 and all(c and '\t' not in c and '\n' not in c for c in r) for r in ASK),True)

# Disjoint from the real basis. Four full windows, two matched, four distinct groups.
# Fake version tokens are never persisted as deployment or authorization evidence.
def v(n):return ('%02x'%n)*32
common=dict(seed=8,split='dev',purpose='minimum_usability_gate',formal_index=v(1),checkpoint=v(2))
hand=dict(expected=dict(common,cache_index=v(3),formal_count=4),
          C2={'static_versions':{'cl807_forward.py':v(4),'storage.py':v(5),
                                 'ledger.py':v(6),'index_mtr_ledger.py':v(7)}})
r1=dict(common,package=v(8),registration=v(9))
d1=dict(r1,SEED=8,FORMAL=v(1),CHECKPOINT=v(2),PLAN_SHA=v(9))
r2=dict(common,formal_count=4,cache_index=v(3),ordinal_code=v(4),canonical_code=v(5),
        formal_reader=v(6),index_builder=v(7))
d2=dict(r2,ordinal_count=4,duplicate_windows=0,missing_cache_windows=0,normalized_digest_mismatches=0)
r5=dict(common,f3_inputs=v(10),a1=v(11),groups=v(12),scorer=v(13),eligibility=v(14),
        windows=v(15),matched=v(16),scene_manifest=v(17),formal_count=4,registered_count=2)
d5=dict(r5,assembled_count=2,unique_matched=2,rehearsal=0,a1_mismatches=0,identity_mismatches=0,
        group_keys=4,distinct_groups=4,missing_group_keys=0,extra_group_keys=0)
pair={'C1':(r1,d1),'C2':(r2,d2),'C5':(r5,d5)}
before=copy.deepcopy((hand,pair))
for lane,(left,right) in pair.items():
    eq(lane+' source keys',sorted(basis['comparison'][lane]['schema']['source']),sorted(left))
    eq(lane+' observation keys',sorted(basis['comparison'][lane]['schema']['check']),sorted(right))
    eq(lane+' paired hand example',compare(hand,lane,left,right),'administrative-match-only')
    eq(lane+' missing original',compare(hand,lane,None,right),'unverified')
    eq(lane+' missing check',compare(hand,lane,left,None),'unverified')
bad=[
 ('C1','package',v(90),'different-package'),
 ('C1','PLAN_SHA',v(91),'export-PLAN_SHA'),
 ('C1','SEED',7,'export-SEED'),
 ('C1','CHECKPOINT',v(92),'export-CHECKPOINT'),
 ('C1','FORMAL',v(93),'export-FORMAL'),
 ('C1','purpose','scoring','scope-purpose'),
 ('C2','formal_index',v(94),'scope-formal_index'),
 ('C2','cache_index',v(95),'different-cache_index'),
 ('C2','ordinal_code',v(96),'different-ordinal_code'),
 ('C2','ordinal_count',3,'ordinal-count'),
 ('C2','duplicate_windows',1,'violations-duplicate_windows'),
 ('C2','missing_cache_windows',1,'violations-missing_cache_windows'),
 ('C2','normalized_digest_mismatches',1,'violations-normalized_digest_mismatches'),
 ('C5','matched',v(97),'different-matched'),
 ('C5','assembled_count',4,'matched-support'),
 ('C5','unique_matched',1,'matched-support'),
 ('C5','rehearsal',1,'violations-rehearsal'),
 ('C5','a1_mismatches',1,'violations-a1_mismatches'),
 ('C5','identity_mismatches',1,'violations-identity_mismatches'),
 ('C5','distinct_groups',3,'group-cardinality'),
 ('C5','missing_group_keys',1,'group-coverage'),
 ('C5','extra_group_keys',1,'group-coverage'),
 ('C5','unexpected_detail',0,'unexpected-fields'),
 ('C5','missing_group_keys',False,'count-type')]
for n,(lane,k,badval,reason) in enumerate(bad,1):
    left,right=pair[lane]
    trial=dict(right)
    trial[k]=badval
    eq('single-field rejection %02d %s %s'%(n,lane,k),compare(hand,lane,left,trial),reason)
eq('fixtures unchanged',(hand,pair)==before,True)
# Field checks above cannot authorize an operation. Output excludes all fixtures.
files={'C125_ADMIN.json':json.dumps(basis,sort_keys=True,ensure_ascii=False,indent=2)+'\n',
       'C125_REQUEST.tsv':'key\toriginal_holder\tadministrative_request\n'+''.join('\t'.join(r)+'\n' for r in ASK)}
for name in files: eq(name+' new',(here/name).exists(),False)
for name,text in files.items():
    data=text.encode('utf-8')
    with (here/name).open('xb') as f:
        f.write(data)
    got=verified(here/name,sha256(data).hexdigest())
    eq(name+' byte comparison',got==data,True)
    if name.endswith('.json'):
        eq('basis readback',json.loads(got)==basis,True)
    else:
        eq('request readback',[tuple(x.split('\t')) for x in got.decode().splitlines()[1:]]==ASK,True)
for i,(p,h) in {**pins,**MORE}.items():
    eq('unchanged C'+str(i),sha256((root/p).read_bytes()).hexdigest(),h)
for p,h in guards.items():verified(p,h)
print('PC JOINT ONLY PASS',len(pair),'positive',2*len(pair),'missing',len(bad),'single changes',len(ASK),'request lines')
