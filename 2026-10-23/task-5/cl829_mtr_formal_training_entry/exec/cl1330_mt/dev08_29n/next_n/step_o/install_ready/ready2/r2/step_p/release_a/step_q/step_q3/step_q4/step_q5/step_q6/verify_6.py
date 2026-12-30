from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "22": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "23": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "26": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "172": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "800": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LINK_29Q6.md",
  "d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520"
 ],
 "801": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LINK_29Q6.txt",
  "00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9"
 ],
 "818": [
  "cl100_f3_scorer\\ego_scorer.py",
  "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"
 ],
 "819": [
  "cl100_f3_scorer\\reference_predictors.py",
  "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb"
 ],
 "820": [
  "cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md",
  "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
 ],
 "823": [
  "cl134_registration_amendment\\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md",
  "9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd"
 ],
 "835": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7818": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "7819": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\ENTRY_CONTACT_5.json",
  "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
 ]
}

import ast, csv, gzip, json
from types import ModuleType
from copy import deepcopy
self_pin()
P['plan']=[str((D/'PLAN_GATE6.md').relative_to(T)),sys.argv[2]]
P['proof']=[str((D/'CLAIMS_PLAN_GATE6.txt').relative_to(T)),sys.argv[3]]
plan=ticket('plan','proof')
ck('plan binds this script',sys.argv[1] in '\n'.join(plan),True)
ticket(800,801)
import numpy as np
payload={k:pin(k) for k in [818,819,820,823,22,23,24,26,171,172,5820,5821,5822,411,413,7165,414,412,5823,7818,7819,835]}
def path(k):
    return T/P[str(k)][0]
def source(k):
    return payload[k].decode('utf-8-sig')
def install_in_memory(i,name):
    ck('fresh name '+name,name in sys.modules,False)
    m=ModuleType(name)
    m.__file__=str(path(i))
    m.__package__=name.rpartition('.')[0]
    if name=='cl131':
        m.__package__=name
        m.__path__=[]
    sys.modules[name]=m
    exec(compile(payload[i],m.__file__,'exec',dont_inherit=True),m.__dict__)
    if name.startswith('cl131.'):
        setattr(sys.modules['cl131'],name.split('.')[1],m)
    return m
def new(name,data):
    with (D/name).open('xb') as f:
        f.write(data)
    ck('output '+name,sha((D/name).read_bytes()),sha(data))
def rejection(name,call,message):
    try:
        call()
    except ValueError as exc:
        ck('NEG '+name,str(exc),message)
    else:
        ck('NEG '+name,'accepted',message)

ck('06/07 input identical',sha(payload[172]),sha(payload[22]))
ck('06/07 caller identical',sha(payload[171]),sha(payload[24]))
ck('freeze line 79',all(s in source(823).splitlines()[78] for s in
   ('共同可比较子集加全名单覆盖','Top-1 ADE 优于 CV','minADE@6 优于 K=6','上界 < 0')),True)
ck('method line 318','nuPlan F3 两比较各自均值及双侧 95% 上界严格 <0' in source(820).splitlines()[317],True)
S=install_in_memory(7818,'software_5')
lib={}
for k,name in [(5821,'cl131'),(5822,'cl131.common'),(411,'cl131.native_rows'),
               (413,'cl131.semantics'),(7165,'cl131.cache_build'),(414,'cl131.model_adapter'),
               (412,'cl131.ledger'),(5823,'cl131.scoring')]:
    ck('A '+name,sha(payload[k]),S.SOURCES[name])
    lib[name]=install_in_memory(k,name)
G=install_in_memory(835,'cl149_gate')
ck('POS exports', [k for k in S.SLOTS+('rehearse',) if not callable(getattr(G,k,None))],[])
ck('POS original aliases',(G.CB is lib['cl131.cache_build'],G.NR is lib['cl131.native_rows'],
                           G.scoring is lib['cl131.scoring']),(True,True,True))
ck('POS release pin',sha(payload[5820]),S.MANIFEST)
ck('POS version pins',(G.SCORER,G.REFERENCE),(sha(payload[818]),sha(payload[819])))
ck('POS eligibility fixed in scorer',("ELIG_SHA = '"+G.ELIGIBILITY+"'") in source(818),True)
rejection('external input wrong SHA',lambda:G.load_ego_scorer(path(818).parent,path(818)),'file version')
es=G._load_pair(path(818).parent)
ck('POS original scorer and references', (sha(Path(es.__file__).read_bytes()),sha(Path(es.RP.__file__).read_bytes())),
   (sha(payload[818]),sha(payload[819])))
ck('no signed eligibility loaded',es.E,None)
# Synthetic eligibility at the dependency boundary, confined to this PC test.
class Artificial:
    @staticmethod
    def ego_evaluation_eligibility(scenario,times):
        track=scenario['tracks'][scenario['metadata']['sdc_id']]
        valid=track['state']['valid']
        return dict(eligible=bool(valid[20]),history_valid_mask=valid[:21],
                    future_scoring_mask=valid[21:51],reasons=[])
es.E=Artificial
# One day with unequal recordings, then a second day. No source lists.
layout=[('r1','d1_v_a',0.),('r1','d1_v_a',0.5),('r2','d1_v_a',0.5),('r3','d2_v_b',0.)]
def serial(o):
    return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
lines=['recording_id,actual_anchor_timestamp_us,model_timestamps_sha256,vehicle_day']
scenes=[]
for i,(rec,day,offset) in enumerate(layout):
    times=[(i+1)*2000000+(j-20)*100000 for j in range(81)]
    lines.append(f'{rec},{times[20]},{sha(serial(times))},{day}')
    scenes.append(dict(metadata=dict(sdc_id='ego',timestamps_us=times),
                       tracks={'ego':dict(type='VEHICLE',state=dict(valid=np.ones(81,dtype=int)))}))
windows=gzip.compress(('\n'.join(lines)+'\n').encode(),mtime=0)
days=b'recording_id,vehicle_day\nr1,d1_v_a\nr2,d1_v_a\nr3,d2_v_b\n'
new('records/mock_6.csv.gz',windows)
new('records/pairs_6.csv',days)
new('records/repeated_6.csv',days.replace(b'r2,',b'r1,'))
wpath=D/'records/mock_6.csv.gz'
mpath=D/'records/pairs_6.csv'
reppath=D/'records/repeated_6.csv'
rows=G.read_window_list(wpath,sha(windows))
pairs=G.read_matched(mpath,sha(days))
ck('POS input order',[(r['recording_id'],r['vehicle_day']) for r in rows],[(r,d) for r,d,_ in layout])
ck('POS day mapping',pairs,dict(r1='d1_v_a',r2='d1_v_a',r3='d2_v_b'))
rejection('file version',lambda:G.read_window_list(wpath,sha(days)),'file version')
rejection('repeated recording',lambda:G.read_matched(reppath,sha(reppath.read_bytes())),'repeated recording')
rejection('date separator',lambda:G.split_vehicle_day('d1'),'vehicle day')
rejection('anchor unchanged',lambda:G.authority_from_scene(scenes[0],2000001),'scene anchor')
hist,auth,outputs,raw,expected={},{},{},{},{}
for i,row in enumerate(rows):
    row['actual_anchor_timestamp_us']=int(row['actual_anchor_timestamp_us'])
    day=pairs[row['recording_id']]
    row['vehicle_id'],row['date']=G.split_vehicle_day(day)
    ident=G.identity(row)
    ck('POS native identity '+str(i),ident,es.identity(row))
    ck('POS explicit day '+str(i),(row['vehicle_id'],row['date']),('v_a','d1') if i<3 else ('v_b','d2'))
    wid=G.wid_of(row)
    ck('POS native key '+str(i),wid,f'{ident[0]}|{ident[1]}|ego')
    auth[ident]=G.authority_from_scene(scenes[i],ident[1])
    hist[ident]=dict(history_xy=np.zeros((21,2)),history_valid=np.ones(21,dtype=int))
    gt=np.zeros((60,2))
    gt[:,0]=1.0
    truth_mask=np.ones(60,dtype=int)
    raw[wid]=(gt,truth_mask)
    expected[ident]=dict(hist[ident],center_gt_trajs=gt,center_gt_trajs_mask=truth_mask)
    modes=np.tile(gt,(6,1,1))
    modes[:,:,0]+=layout[i][2]
    outputs[ident]=dict(trajectories=modes,probabilities=np.full(6,1/6))
keys=list(hist)
wids=list(raw)
asm=dict(eval_list=rows,hist=hist,authority=auth,model_outputs=outputs,
         identities_sha256=sha(serial([list(k) for k in keys])))
class Reader:
    def __init__(self):
        self.gate=lib['cl131.common'].check_split('synthetic','minimum_usability_gate')
        self.calls=[]
        self.raw=deepcopy(raw)
    def get(self,wid):
        self.calls.append(wid)
        return self.raw[wid]
def run(a):
    reader=Reader()
    got,n=G.run_gate(es,a,reader)
    ck('POS reader order and count',(reader.calls,n),(wids,len(rows)))
    return got
def before(tag,a,why,reader=None):
    if reader is None:
        reader=Reader()
    rejection(tag,lambda:G.run_gate(es,a,reader),why)
    ck('NEG no consumption '+tag,reader.calls,[])
ck('POS rehearsal',G.rehearse(es,Artificial,asm),
   dict(identities_sha256=asm['identities_sha256'],windows=4))
rejection('eligibility identity',lambda:G.rehearse(es,None,asm),'eligibility binding')
before('A1 mismatch',dict(asm,identities_sha256='1'*64),'identity order')
before('A1 order',dict(asm,eval_list=rows[::-1]),'identity order')
before('repeated anchor',dict(asm,eval_list=rows+[rows[0]]),'window uniqueness')
bad=deepcopy(asm)
bad['authority'][keys[0]]['model_timestamps_sha256']='2'*64
before('time signature',bad,'authority identity')
bad=deepcopy(asm)
bad['eval_list'][0]['date']='d3'
before('vehicle day',bad,'day binding')
bad=deepcopy(asm)
bad['model_outputs'].pop(keys[-1])
before('absent output',bad,'assembly keys')
b=Reader()
b.gate['purpose']='scoring'
before('purpose',asm,'reader purpose',b)
b=Reader()
b.gate['split']='dev'
before('locked',asm,'reader split',b)
original=es.score(rows,expected,auth,outputs)
got=run(asm)
ck('POS complete original result',got==original,True)
ck('POS day vs pooled',[got['aggregate']['model_top1_ade'][k] for k in
   ('total','contrast_pooled_window_mean','n_recordings','n_days')],[187.5,250.0,3,2])
top='top1_vs_cv'
best='minade6_vs_k6'
def verdict(result):
    gate=result['minimum_usability_gate']
    return tuple(gate['comparisons'][s]['passed'] for s in (top,best))+(gate['passed'],)
ck('POS two passes',verdict(got),(True,True,True))
for k in (top,best):
    stats=got['minimum_usability_gate']['comparisons'][k]
    ck('POS strict and paired '+k,[stats[f] for f in ('computable','n_days','mean_mm','upper_mm',
       'replicates','seed','upper_index')],[True,2,-812.5,-625.,10000,20261021,9749])
# One field, top-1 of the second day. Tie in probabilities keeps mode zero.
bad=deepcopy(asm)
bad['model_outputs'][keys[-1]]['trajectories'][0,:,0]=0.
result=run(bad)
ck('NEG top tie',verdict(result),(False,True,False))
stats=result['minimum_usability_gate']['comparisons'][top]
ck('NEG upper equality',(stats['mean_mm']<0,stats['upper_mm']),(True,0.0))
# Isolate the second comparison by changing only its second day difference.
g=es.minimum_usability_gate([-625.,-1000.],[-625.,0.])
ck('NEG K6 upper equality',verdict(dict(minimum_usability_gate=g)),(True,False,False))
g=es.minimum_usability_gate([-625.,-1000.],[-625.,float('nan')])
ck('NEG nonfinite',(g['comparisons'][best]['computable'],g['passed']),(False,False))
bad=deepcopy(asm)
bad['hist'][keys[-1]]['history_valid'][:20]=0
result=run(bad)
ck('NEG excluded stays in coverage',(result['coverage']['listed'],result['coverage']['with_record'],
   result['paired_subset']['windows'],result['paired_subset']['excluded'],
   result['minimum_usability_gate']['comparisons'][top]['computable'],verdict(result)),
   (4,4,3,1,False,(False,False,False)))
reader=Reader()
reader.raw[wids[0]][1][0]=0
try:
    G.run_gate(es,asm,reader)
except es.ScoringStopped as exc:
    ck('NEG mask disagreement',exc.report['field'],'center_gt_trajs_mask[:30]')
else:
    ck('NEG mask disagreement','accepted','stopped')
bad=deepcopy(asm)
bad['authority'][keys[0]]['scenario']['tracks']['ego']['state']['valid'][21]=0
rejection('incomplete authority',lambda:G.rehearse(es,Artificial,bad),'authority completeness')
# Only this source and its review record are for release review.
b=payload[835]
imports=[ast.dump(n,include_attributes=False) for n in ast.parse(b).body if isinstance(n,(ast.Import,ast.ImportFrom))]
publication=dict(origin='INDEPENDENT_CURRENT_RELEASE',scope='SOFTWARE_ONLY_NO_DATA',
                 file='cl149_gate.py',module='cl149_gate',cl131_manifest=sha(payload[5820]),
                 sha256=sha(b),size=len(b),imports=imports,version=G.VERSION,
                 review='PENDING_REVIEW',history='UNVERIFIED',authorization=False,
                 scorer=sha(payload[818]),reference=sha(payload[819]),eligibility=G.ELIGIBILITY,
                 consumers=dict(f3_inputs=sha(payload[22]),scoring_entries=sha(payload[24])),
                 requirements=['independent issuer approval','host specific mapping',
                 'pre-import review and runtime witness','explicit 81 timestamps_us in metadata',
                 'matched recording_id,vehicle_day projection','original eligibility module'])
publication_bytes=serial(publication)+b'\n'
def test_port(pub,code=b):
    # This mapping has no authority, is never written and never reaches a station.
    release=serial(pub)+b'\n'
    trial=sha(b'synthetic proof only')
    mapping={k:S.item(k,v) for k,v in S.SOURCES.items()}
    mapping['cl149_gate']=S.item('cl149_gate',sha(b))
    mem=serial(dict(files=mapping,seed=20261006,host=S.HOST,scope=S.ROLE,attempt=trial,
                    imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True,
                    release=sha(release)))
    return S.bind(code,release,sha(release),mem,sha(mem),seed=20261006,attempt=trial)
bound=test_port(publication)
ck('POS 06 port no grant',(bound['release'],bound['authorization'],bound['history']),
   (sha(publication_bytes),False,'UNVERIFIED'))
rejection('altered bytes',lambda:test_port(publication,b+b' '),'release bytes')
rejection('wrong origin',lambda:test_port(dict(publication,origin='SITE')),'issuer role')
rejection('wrong imports',lambda:test_port(dict(publication,imports=[])),'import inventory')
rejection('expanded scope',lambda:test_port(dict(publication,scope='OTHER')),'publisher')
ck('candidate stable',sha(path(835).read_bytes()),sha(b))
ck('plan stable',sha((D/'PLAN_GATE6.md').read_bytes()),sys.argv[2])
self_pin()
new('PUBLICATION_6.json',publication_bytes)
print('CANDIDATE',G.VERSION,'source',sha(b),'size',len(b),'publication',sha(publication_bytes))
print('PASS synthetic Q6 only')
