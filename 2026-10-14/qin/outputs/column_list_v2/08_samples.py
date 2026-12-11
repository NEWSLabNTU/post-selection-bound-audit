import os,sys,pathlib,json,hashlib,numpy as np,torch
torch.set_num_threads(1)
base=pathlib.Path('/root/autodl-tmp');out=base/'column_list_v2';src=base/'data_size_learning_curve_v1'
print('RUNTIME',json.dumps(dict(python=sys.version,numpy=np.__version__,torch=torch.__version__,cuda_visible=os.environ.get('CUDA_VISIBLE_DEVICES'),threads=torch.get_num_threads(),nice=os.getpriority(os.PRIO_PROCESS,0))))
manifest=json.loads((out/'source_manifest.json').read_text());samples=json.loads((out/'sample_windows.json').read_text());evidence=[]
for name in ['SF','WF']:
 for row in samples[name]:
  d=src/'data'/name/row['scene_id'];p=d/'native.npz'
  with np.load(p,allow_pickle=False) as a:
   pool=a['pool'];matrix=a['matrix'];baseline=a['baseline_agents'];hist_times=a['history_times'] if 'history_times' in a.files else None
  raw=(d/'complete.json').read_bytes();obj=json.loads(raw);tokens=obj['tokens'];del obj
  for f,fields in [(p,['pool','matrix','baseline_agents','history_times']),(d/'complete.json',['tokens'])]:
   manifest.append(dict(path=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),fields_accessed=fields))
  assert pool.shape==(row['N'],20,9) and len(tokens)==row['N']
  t=pool[:,:,5:8];valid=np.all((t==0)|(t==1),axis=2)&(t.sum(2)==1)
  ids=pool[:,0,4].astype(int);assert len(set(ids))==len(ids)
  survivor_to_pool=np.argsort(ids,kind='stable');pre=pool[survivor_to_pool]
  ten=torch.from_numpy(pre.copy());dist=(ten[:,:,:2]**2).sum(dim=-1);dist[(ten[:,:,0]==0)&(ten[:,:,1]==0)]=1e8
  key=dist.min(dim=1).values;order=key.argsort().numpy();reproduced=survivor_to_pool[order]
  sorted_key=key[torch.from_numpy(order)].numpy();old_maxdiff=None;original_match=None
  if name=='SF':
   pp=d/'pools'/(row['scene_id']+'.npz')
   with np.load(pp,allow_pickle=False) as a:orig=a['original_indices'];old=a['dist2']
   old_maxdiff=float(np.max(np.abs(sorted_key-old)));original_match=np.array_equal(order,orig)
   manifest.append(dict(path=str(pp),sha256=hashlib.sha256(pp.read_bytes()).hexdigest(),fields_accessed=['original_indices','dist2']))
  k=row['K'];r=dict(model=name,scene_id=row['scene_id'],N=row['N'],K=k,input_path=str(p),
   raw_survivor_ids=ids[survivor_to_pool].tolist(),recomputed_original_indices=order.tolist(),
   pool_indices_exact=bool(np.array_equal(reproduced,np.arange(len(pool)))),tokens_exact=bool([tokens[int(i)] for i in reproduced]==tokens),
   sf_recorded_original_indices_exact=None if original_match is None else bool(original_match),key_max_difference_vs_saved=old_maxdiff,
   saved_key_available=name=='SF',rank_K_key_m2=float(sorted_key[k-1]),rank_Kplus1_key_m2=float(sorted_key[k]),
   boundary_tie=bool(sorted_key[k-1]==sorted_key[k]),equal_key_excess=len(sorted_key)-len(np.unique(sorted_key)),
   baseline_topK_equal=bool(np.array_equal(baseline[1:],pool[:k])),
   history_relative_to_anchor_s=None if hist_times is None else hist_times.tolist(),agents=[])
  indices=list(range(k-3,k))+list(range(k,min(k+3,len(pool))))
  for i in indices:
   x=pool[i];v=valid[i]
   ar=dict(pool_index=i,rank=i+1,part='S0_last3' if i<k else 'outside_first3',token=tokens[i],
    min_20=x.min(0).tolist(),max_20=x.max(0).tolist(),valid_frames=int(v.sum()),
    missing_rows_all_ones=bool(np.all(x[~v]==1)),type_one_hot_all_20=bool(v.all()),
    timestamp_strictly_increasing_all_20=bool(np.all(np.diff(x[:,8])>0)),
    timestamp_strictly_increasing_valid=bool(np.all(np.diff(x[v,8])>0)),
    valid_min=x[v].min(0).tolist(),valid_max=x[v].max(0).tolist())
   r['agents'].append(ar)
  assert matrix.ndim==3 and matrix.shape[1:]==(20,32)
  def coord(colx,coly):
   xy=matrix[:,:,[colx,coly]].reshape(-1,2);return dict(min_m=xy.min(0).tolist(),max_m=xy.max(0).tolist())
  r['map']=dict(shape=list(matrix.shape),lane_and_connector_count=len(matrix),segments_per_lane=20,
   centerline_segment_start=coord(-1,-2),centerline_segment_end=coord(-3,-4),
   left_boundaries=coord(-12,-13),right_boundaries=coord(-14,-15),
   lane_flag_unique=np.unique(matrix[:,:,-5]).tolist(),crosswalk_count_in_input=0,sidewalk_count_in_input=0)
  evidence.append(r);print('SAMPLE_RESULT',json.dumps(r,ensure_ascii=False))
(out/'sample_evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=1))
(out/'source_manifest.json').write_text(json.dumps(manifest,indent=1))
for rel,ranges in [('sources/nuplan/database/nuplan_db/nuplan_scenario_queries.py',[(401,452),(452,558)]),
 ('sources/confirmation_assets_v1/projects/skillformer/Wayformer/wf_dataset.py',[(1,32),(73,88),(216,228)]),
 ('sources/selector_selection_conditioned_v1/direct_wayformer/Wayformer/wf_dataset.py',[(1,32),(73,94)]),
 ('sources/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py',[(137,158),(290,340),(630,653)]),
 ('sources/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py',[(265,305)])]:
 lines=(out/rel).read_text().splitlines();print('EXCERPT',rel)
 for start,end in ranges:
  for i in range(start-1,min(end,len(lines))):print(f'{i+1:4}: {lines[i]}')
