# coding: utf-8
from pathlib import Path
import sys
sys.path.insert(1,str(Path(__file__).resolve().parents[2]/'cl1304_keyan10_execution/work'))
from context4 import *
import context4 as ctx4
P=R
R=Path(__file__).resolve().parents[1]
ctx4.R=R
batch('ZA',0,R,'OWNER_CL1305.txt RELAY_CL1305.txt REGISTER_CL1305.tsv')
batch('ZA',3,P,'INDEX_CL1304.tsv SUMMARY_CL1304_r2.md CLAIMS_SUMMARY_CL1304_r2.txt TALLY_CL1304.tsv')
def pin5(t,fil):new(t,fil)
def obs(i,n,h):batch('YS',i,ssh/(str(n)+'_10.4.42.'+str(h)),'stdout.txt request.txt meta.json')
def skim(k,a=1,b=0,w=130):
 for i,l in enumerate(doc(k),1):
    if i<a or b and i>b or not l.strip():continue
    if l.startswith("## 原件定位"):break
    print(i,re.sub(r'\[C\d+\]','',l)[:w])
def picks(k,rx,w=100,count=12):
 for i,l in [(i,l) for i,l in enumerate(doc(k),1) if re.search(rx,l,re.I)][:count]: print(i,l[:w])
obs(1,9484,241)
obs(4,9485,243)
batch("YS",7,R/"work","obs118.txt obs142.txt obs133.txt obs139.txt check118.sh check142.sh check133.sh check139.sh")
new("ZA07",R/"RETURN_AUTH.txt")
batch('DB',1,R/'dense','b12.py b3.py receive.py storage.py')
new('WT01',wf.parent/'phase_b/scripts/s3_read_all_wf_r2.py')
new('WT02',wf.parent/'phase_b/code_from_142/unitraj/datasets/wayformer_dataset.py')
new('WT03',wf.parent/'phase_b/code_from_142/unitraj/datasets/base_dataset.py')
batch('XR',1,reader/'cl1257_main','main_candidate_r2.py primitives.py r9_input.py review_inputs.py')
batch('WT',4,R/'wayformer','binding.py train_private.py order.py')
new('WT07',identify('WT01').parent/'s3_paths_wf.py')
for ix,line in enumerate(doc('WW06')[177:],1):
 _,file,_,expected,_=line.split(chr(96))
 direct('WV%02d'%ix,T/file,expected)
batch('WT',8,R/'wayformer','MODULE_WOMD_v0_5_CL1305_DRAFT.txt MODULE_04_05.diff')
batch('XR',5,reader/'cl1084_g/candidate','reader_r2.py ledger.py')
batch('XR',7,reader.parent/'code/womdr','seed_main.py items18.py scoring.py provider.py joint_main.py')
new('XR12',reader/'cl1114_h/policies/policies.py')
new('XR13',reader.parent/'code/f0_seed3.py')
new('XR14',R/'work/module5.py')
dev=reader.parent/'s12/records/cl885_candidate_and_A/candidate/dev35'
batch('DX',1,dev/'cl298','cl298_core.py features.py cl240_core.py cl253_core.py cl259_core.py analysis_core.py cl243_core.py cl245_core.py')
batch('DX',10,dev/'womdr','arms.py items18.py item12.py draws.py common.py scoring.py seed_main.py')
new('DX17',dev/'frozen/statistics_core.py')
new('DX18','cl1114*/DISPATCH*.md')
new('DX19','cl1262*/REVIEW*.md')
batch('DX',20,R,'work/evidence5.py evidence/SEARCH.tsv readers/womdr/items18_k31.py readers/ITEMS18.diff')
new('DX24',mt/'DELIVERY_CL829_WOMD_241_SCIENTIFIC_RESULTS_r1.md')
new('DX25',dev/'cl298/cl244_core.py')
new('DX26',reader/'cl1114_h/mtr/adapter.py')
batch('RX',1,R/'readers','native.py independent.py k6_cells.py')
new('WT10',P/'wayformer/SIGN_WF_TRAIN_CL1304_r2.md')
batch('AX',1,R/'auto','SCHEMA56.tsv PEAK.tsv OVERLAY.diff core/interface.py core/runner.py core/observe.py core/spec.py core/resident.py core/policy.py core/fields.py')
new('AX11',R/'work/hcheck.py')
new('WT11',R/'wayformer/FIRST_CL1305.md')
new('AX12',R/'auto/core/reducer.py')
batch('NU',1,R/'wf142','TREE142_r5.tsv IMPORTS.tsv parent142.py')
new('NU04',wanu/'fit241/code/frozen/cl131/cl131/native_rows.py')
for i,k in enumerate(['model.py','project_r2.py','run_stage_b_r6.py'],5):
 z=next(z for z in readtsv(R/'wf142/TREE142_r5.tsv') if z['relative_to_code']==k)
 direct('NU%02d'%i,Path(z['candidate_on_PC']),z['sha256'])
new('NU08',R/'work/plan5.py')
new('DB05',R/'dense/DISK.tsv')
new("AX13",R/'auto/PAIR_CL1305.md')
obs(15,9486,241)
obs(18,9487,243)
batch('YS',21,R/'work','obs118end.txt obs142end.txt obs133end.txt obs139end.txt check118end.sh check142end.sh check133end.sh check139end.sh check243total.sh')
obs(30,9488,241)
batch('NY',1,R,'work/count5.py site/NDP_0236.tsv')
obs(33,9489,241)
new('DB06',R/'dense/train_check.py')
new('NY03',R/'site/ETA.tsv')
new('NY04',R/'work/eta5.py')
new('RX04',R/'readers/joint.py')
batch('NY',5,R,'work/eta5r2.py site/ETA_r2.tsv')
batch('NY',7,R,'dense/DISK_0236.tsv site/OBS.tsv work/late5.py STATIC.tsv readers/READERS_CL1305.md')
new("NY12",R/'site/OPERATIONS_CL1305_r2.md')
batch('NY',13,R,'auto/CLAIMS_PAIR_CL1305.txt wayformer/CLAIMS_FIRST_CL1305.txt readers/CLAIMS_READERS_CL1305.txt site/CLAIMS_OPERATIONS_CL1305_r2.txt')
batch('ZZ',2,R,'DECISIONS_CL1305.tsv CHECKS_CL1305.tsv work/reconcile5.py')
