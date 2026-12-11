import tarfile,subprocess
from pathlib import Path
r=Path(__file__).resolve().parents[2]; out=Path(__file__).parent
w='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
with tarfile.open(out/'sources.tar','w') as t:
 for rel in ['densetnt/formal','ndpnet/formal','ndpnet/executor/native','shared']:
  for f in (r/rel).rglob('*'):
   if f.is_file() and f.suffix in ['.py','.pyx','.yaml','.h','.cpp'] and '__pycache__' not in f.parts:
    t.add(f,arcname='sources/'+str(f.relative_to(r)).replace('\\','/'))
 t.add(r/'ndpnet/executor/build_training_scene_graph.py',arcname='sources/ndpnet/executor/build_training_scene_graph.py')
 for n in ['predict_ledger_r4.py','shared_actions.py','registered_pool.py']:
  t.add(r/'post_checkpoint_executor/work'/n,arcname='entry/'+n)
 t.add(r/'shared/womd_roster.py',arcname='entry/womd_roster.py')
 t.add(r/'densetnt/executor/records/scenario_descriptor_set.pb',arcname='entry/scenario_descriptor_set.pb')
cmd=['ssh','-F','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-i',str(Path.home()/'.ssh/id_ed25519'),'thsxw@10.4.42.133',f'tar xf - -C {w}']
with (out/'sources.tar').open('rb') as f: subprocess.run(cmd,stdin=f,check=True)
