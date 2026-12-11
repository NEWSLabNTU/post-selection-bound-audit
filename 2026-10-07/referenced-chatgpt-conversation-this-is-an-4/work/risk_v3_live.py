from pathlib import Path
import json,collections,subprocess
r=Path('/root/autodl-tmp/wf_risk_cd_gpu_v3')
for name in ['transfer_progress.json','transfer_complete.json','results/progress.json','results/complete.json']:
 p=r/name
 if p.exists():
  d=json.loads(p.read_text());print(name,{k:v for k,v in d.items() if isinstance(v,(int,str,bool,float))})
for area in ['native/WF','native/SF','features','gains']:
 files=list((r/area).glob('*/complete.json'));rows=[json.loads(p.read_text()) for p in files];print(area,len(rows),dict(collections.Counter(x['status'] for x in rows)))
 errors=[x for x in rows if x['status']!='passed'];print('FIRST_ERROR',area,{k:errors[0].get(k) for k in ['scene_id','error','reason']} if errors else None)
for name in ['dispatch.log','run.log']:
 p=r/name
 if p.exists():print(name,p.read_text()[-1500:])
logs=list((r/'logs').glob('*'));logs=sorted(logs,key=lambda p:p.stat().st_mtime,reverse=True)
for p in logs[:3]:print('RECENT_LOG',p.name,p.read_text()[-1100:])
print('GPU',subprocess.run(['nvidia-smi','--query-gpu=name,utilization.gpu,memory.used','--format=csv,noheader'],capture_output=True,text=True).stdout.strip())
print('GPU_PROCESSES',subprocess.run(['nvidia-smi','--query-compute-apps=pid,process_name,used_gpu_memory','--format=csv,noheader'],capture_output=True,text=True).stdout.strip())
