"""Freeze city/group splits without reading new gains or native tensors."""
import csv,time
from common import *
def main():
 assert not (ROOT/'REGISTRATION.json').exists(),'Keep original registration'
 part=read(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json')
 rows=[r for r in part['rows'] if r['partition']=='ordinary_development'];assert len(rows)==80
 sealed=set(part['sealed_confirmation_groups']);cities=sorted({r['city'] for r in rows});assert len(cities)==4
 split={str(f):dict(test=[],train=[],sizes={}) for f in range(5)}
 for city in cities:
  rr=sorted([r for r in rows if r['city']==city],key=lambda r:digest(['data-size-v1','outer',r['group']]))
  assert len(rr)==20
  for f in range(5):split[str(f)]['test'].extend(r['group'] for r in rr[f*4:f*4+4])
 groups={r['group'] for r in rows};city_by_group={r['group']:r['city'] for r in rows}
 for f,s in split.items():
  s['train']=sorted(groups-set(s['test']));assert len(s['train'])==64
  for size in [20,40,64]:
   chosen=[]
   for city in cities:
    rr=sorted([g for g in s['train'] if city_by_group[g]==city],key=lambda g:digest(['data-size-v1','size',f,g]));chosen+=rr[:size//4]
   inner=[[] for _ in range(4)]
   for city in cities:
    rr=sorted([g for g in chosen if city_by_group[g]==city],key=lambda g:digest(['data-size-v1','inner',f,g]))
    for j,g in enumerate(rr):inner[(j+cities.index(city))%4].append(g)
   assert sorted(g for a in inner for g in a)==sorted(chosen)
   s['sizes'][str(size)]=dict(train=chosen,inner_validation=inner)
  assert set(s['sizes']['20']['train'])<=set(s['sizes']['40']['train'])<=set(s['sizes']['64']['train'])
  assert set(s['test']).isdisjoint(s['train'])
 with (BASE/'power_capacity_audit_v1/development_anchors.csv').open(encoding='utf-8-sig',newline='') as q:anchors=list(csv.DictReader(q))
 queue=[]
 for q in anchors:
  assert q['group'] in groups and q['group'] not in sealed
  q.update(timestamp_us=int(q['timestamp_us']),N_lower=int(q['N_lower']),N_upper=int(q['N_upper']))
  queue.append(q)
 assert len(queue)==994 and len({q['scene_id'] for q in queue})==994
 tm=read(BASE/'pilot_variance_v1/teacher_manifest.json');assert len(tm['policies'])==30 and len(tm['donors'])==5
 for d in tm['donors']:
  assert not set(d.get('train_recordings',[]))&groups
  peers=[p for p in tm['policies'] if p['fold']==d['fold']]
  assert peers and all(set(p['train_ids'])==set(d['train_scene_ids']) for p in peers),'Donor training bound differs from audited policies'
 for p in tm['policies']:assert p['objective']=='A' and not set(p['train_recordings'])&groups
 write(ROOT/'teacher_manifest.json',tm)
 plan=dict(version=1,outer_splits=split,queue=queue,city_by_group=city_by_group,groups=sorted(groups),models=['SF','WF'],K=dict(SF=18,WF=19),sizes=[20,40,64],seeds=[20261006,20261007,20261008],checkpoints=[50,100,250,500,1000],lr=.001,WD=.0001,clip=5.,pairs=512,epsilon=1e-5,gain_batch=8,full_batch=True,device='cuda',threads=2,sample_rule='unchanged capacity registered anchors',primary='all-window recording-equal U',main_contrast=[64,40],secondary_contrast=[64,20],no_confirmation=True,training_frontend=False,selection_frontend='Frozen unseen old donor assigned by outer fold; same across sizes/inner/seed',oldA_policies=15,training_weight='equal legal-action windows',update='full training legal-window population shared forward, one AdamW step',epochs_equal_updates=True,empirical_CI='two-sided95 recording-mean t',planning_effect_m=.01,scientific_status='exploratory',subset_selection='single fixed nested city-stratified draw; no outcome selection',batch_singleton_tolerance_m=2e-5,repeat_tolerance=1e-5,backbone_checkpoint_freeze=True)
 write(ROOT/'plan.json',plan)
 names=['PROTOCOL.md','plan.json','teacher_manifest.json','common.py','prepare.py','data.py','train.py','choose.py','evaluate.py','report.py','orchestrate.py','tests.py','shared_ranker.py']
 reg=dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),before_new_exhaustive_gains_and_size_training=True,pilot_mean_and_SD_already_seen=True,files_SHA256={n:sha(ROOT/n) for n in names},scope_SHA256=sha(BASE/'local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json'),anchors_SHA256=sha(BASE/'power_capacity_audit_v1/development_anchors.csv'),partition_SHA256=sha(BASE/'data_expansion_audit_v1/NEW_DATA_PARTITION.json'),no_confirmation=True,no_UniTraj_execution=True)
 write(ROOT/'REGISTRATION.json',reg)
 print('REGISTERED',len(queue),'windows',len(groups),'recordings',flush=True)
if __name__=='__main__':main()
