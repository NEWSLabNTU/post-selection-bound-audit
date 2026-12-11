from pathlib import Path
import hashlib,json
r=Path(__file__).resolve().parent
t=r.parents[4]
base=t/'cl471_wayformer_training/remote/ssh142_log'
records={}
for n in (1668,1669,1670):
 d=base/('%04d_10.2.15.142'%n)
 records[n]={'meta':json.loads((d/'meta.json').read_bytes()),'files':{}}
 for name in ('request.txt','stdout.txt','stderr.txt','meta.json'):
  p=d/name
  records[n]['files'][name]={'path':str(p.relative_to(t)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
snap=json.loads(next(x[4:] for x in (base/'1670_10.2.15.142/stdout.txt').read_text(encoding='utf8').splitlines() if x.startswith('OBS ')))
with (r/'submission_index.json').open('x',encoding='utf8') as f:
 json.dump({'attempt':snap['attempt'],'submission_call':1669,'runner':snap['runner'],'training':snap['training'],'admission':snap['admission'],'runner_live':snap['runner_live'],'training_live':snap['training_live'],'observed_utc':snap['time'],'records':records},f,indent=2)
