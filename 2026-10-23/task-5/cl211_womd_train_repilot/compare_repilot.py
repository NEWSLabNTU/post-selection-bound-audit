import pathlib,json,pickle,hashlib,collections,math,shutil
import h5py
R=pathlib.Path('/mnt/evo/thsxw/womd_train'); L=R/'cl211_logs'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
a=R/'repilot_a';b=R/'repilot_b'
ca=a/'converted/00008';cb=b/'converted/00008'
names=sorted(p.name for p in ca.glob('sd_*.pkl'))
assert names and names==sorted(p.name for p in cb.glob('sd_*.pkl'))
scene_same=sum(sha(ca/n)==sha(cb/n) for n in names)
ha=a/'cache/training-00008';hb=b/'cache/training-00008'
normalized=[]
for root in (ha,hb):
 v=pickle.loads((root/'file_list.pkl').read_bytes())
 for item in v.values():
  assert item['h5_path'].startswith(str(root))
  item['h5_path']='<H5_ROOT>'+item['h5_path'][len(str(root)):]
 normalized.append(pickle.dumps(v,protocol=pickle.HIGHEST_PROTOCOL))
stats=[json.loads((L/n/'pilot_result.json').read_text()) for n in ('repilot_a','repilot_b')]
conv=[json.loads((r/'converted/00008/conversion_stats.json').read_text()) for r in (a,b)]
types=collections.Counter()
with h5py.File(ha/'0.h5','r') as f:
 for g in f.values(): types[str(g['center_objects_type'][()])]+=1
cache=stats[0]['cache_bytes']*100; converted=conv[0]['output_bytes']*100
free=shutil.disk_usage('/mnt/evo').free
temporary=8*(stats[0]['temporary_bytes']+stats[0]['cache_bytes']+conv[0]['output_bytes'])
steps=math.ceil(stats[0]['samples']*100/128)
result=dict(scene_count=len(names),byte_identical_scenes=scene_same,h5_sha256=[sha(r/'0.h5') for r in (ha,hb)],normalized_file_list_sha256=[hashlib.sha256(v).hexdigest() for v in normalized],runs=stats,conversion=conv,target_types=dict(types),projected_samples=stats[0]['samples']*100,projected_cache_bytes=cache,projected_converted_bytes=converted,temporary_allowance_bytes=temporary,free_bytes=free,space_deficit_bytes=max(0,cache+converted+temporary+100000000000-free),steps_per_epoch=steps,estimated_seconds_per_seed_100_epochs=steps*.39*100)
result['determinism_pass']=scene_same==len(names) and len(set(result['h5_sha256']))==1 and normalized[0]==normalized[1]
result['stage2_allowed']=result['determinism_pass'] and result['space_deficit_bytes']==0
(L/'stage1_result.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
