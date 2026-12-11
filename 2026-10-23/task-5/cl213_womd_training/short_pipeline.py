import pathlib,subprocess,json,os,hashlib,time,traceback
B=pathlib.Path('/home/thsxw/womd_training/cl213');PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def env(d):
 e=dict(os.environ);e.update(PYTHONDONTWRITEBYTECODE='1',MPLCONFIGDIR=str(d/'runtime/mpl'),XDG_CACHE_HOME=str(d/'runtime/cache'),TMPDIR=str(d/'runtime/tmp'),TORCH_HOME=str(d/'runtime/torch'),PYTHONPATH='/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet')
 for k in ('ATEN_CPU_CAPABILITY','MKL_CBWR'):e.pop(k,None)
 return e
try:
 with (B/'data_gate.log').open('xb') as f:subprocess.run([PY,'-B',str(B/'data_gate.py')],env=env(B/'short_a'),stdout=f,stderr=subprocess.STDOUT,check=True)
 for name in ('short_a','short_b'):
  d=B/name
  gpu=subprocess.check_output(['nvidia-smi'],text=True);(d/'gpu_before.txt').write_text(gpu)
  mem=subprocess.check_output(['nvidia-smi','--query-gpu=index,memory.free','--format=csv,noheader,nounits'],text=True)
  assert dict((int(a),int(b)) for a,b in (line.split(',') for line in mem.splitlines()))[1]>=12288,'GPU_FREE_BELOW_12GIB'
  cfg=d/'configs'/('prepared_'+name+'.json');h=hashlib.sha256(cfg.read_bytes()).hexdigest()
  with (d/'entry.log').open('xb') as f:
   start=time.time();p=subprocess.Popen([PY,'-B','-I','-S',str(d/'entry_launcher.py'),'--mode','segment','--config',str(cfg),'--config-sha256',h],env=env(d),stdout=f,stderr=subprocess.STDOUT)
   (d/'launch.json').write_text(json.dumps(dict(pid=p.pid,started_at=start,gpu=1,config_sha256=h)))
   rc=p.wait();(d/'exit.json').write_text(json.dumps(dict(returncode=rc,elapsed_seconds=time.time()-start)))
   assert rc==0,(name,rc)
 with (B/'short_compare.log').open('xb') as f:subprocess.run([PY,'-B',str(B/'compare_short.py')],env=env(B/'short_b'),stdout=f,stderr=subprocess.STDOUT,check=True)
 (B/'short_pipeline_terminal.json').write_text(json.dumps(dict(status='PASS')))
except BaseException as e:
 (B/'short_pipeline_terminal.json').write_text(json.dumps(dict(status='STOP',error=str(e),traceback=traceback.format_exc())));raise
