import os,pathlib,subprocess,json,concurrent.futures,shutil,hashlib,pickle,time
R=pathlib.Path('/mnt/evo/thsxw/womd_train'); L=R/'cl211_logs'; C=L/'full_code'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8388608),b''):h.update(b)
 return h.hexdigest()
def normalized(p):
 v=pickle.loads((p/'file_list.pkl').read_bytes())
 for i in v.values():
  assert i['h5_path'].startswith(str(p)); i['h5_path']='<H5_ROOT>'+i['h5_path'][len(str(p)):]
 return pickle.dumps(v,protocol=pickle.HIGHEST_PROTOCOL)
def run(shard):
 root=R/'cache_v2'/('training-'+shard); log=L/'shards'/shard
 if (root/'DONE.json').exists():return json.loads((root/'DONE.json').read_text())
 if shutil.disk_usage('/mnt/evo').free<70000000000:return dict(shard=shard,status='PAUSED_SPACE')
 resume=log.exists()
 if resume:
  assert shard=='00953' and not list(root.iterdir())
  assert json.loads((log/'writer_stop.json').read_text())['message']=='STOP: less than 1 GB pilot headroom after reserve'
 log.mkdir(parents=True,exist_ok=resume)
 env=dict(os.environ,CL211_RUN='full',CL208_SHARD=shard)
 with (log/('console_resume.log' if resume else 'console.log')).open('xb') as f: rc=subprocess.call(['bash',str(C/('run_resume_00953.sh' if resume else 'run_shard.sh'))],env=env,stdout=f,stderr=subprocess.STDOUT)
 if rc:return dict(shard=shard,status='STOP_SHARD',exit_code=rc)
 s=json.loads((log/'pilot_result.json').read_text()); s.update(shard=shard,status='DONE')
 if shard=='00008':
  ref=R/'repilot_a/cache/training-00008'; a=R/'repilot_a/converted/00008';b=R/'converted_v2/00008'
  names=sorted(x.name for x in a.glob('sd_*.pkl'))
  assert names==sorted(x.name for x in b.glob('sd_*.pkl')) and all(sha(a/n)==sha(b/n) for n in names)
  assert sha(root/'0.h5')==sha(ref/'0.h5') and normalized(root)==normalized(ref),'STOP_DETERMINISM_FULL'
 (root/'DONE.json').write_text(json.dumps(s,indent=2));return s
if __name__=='__main__':
 started=time.time(); shards=json.loads((C/'shards.json').read_text()); results=[]
 first=run('00008');results.append(first)
 (L/'full_status.json').write_text(json.dumps(results,indent=2))
 assert first['status']=='DONE','FIRST_SHARD_FAILED'
 remaining=[s for s in shards if s!='00008']
 for start in range(0,len(remaining),10):
  if shutil.disk_usage('/mnt/evo').free<70000000000:break
  with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool: results.extend(pool.map(run,remaining[start:start+10]))
  (L/'full_status.json').write_text(json.dumps(results,indent=2))
  with (L/'df_full.log').open('ab') as f:subprocess.run(['df','-B1','/mnt/evo'],stdout=f)
 (L/'full_exit.json').write_text(json.dumps(dict(elapsed_seconds=time.time()-started,completed=len(results),done=sum(s['status']=='DONE' for s in results),free_bytes=shutil.disk_usage('/mnt/evo').free)))
