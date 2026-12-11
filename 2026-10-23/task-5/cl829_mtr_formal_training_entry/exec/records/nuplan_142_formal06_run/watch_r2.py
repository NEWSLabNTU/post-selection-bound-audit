from pathlib import Path
import json,re,subprocess,sys,time
from datetime import datetime,timezone
r=Path(__file__).resolve().parent
t=r.parents[3]
wrapper=t/'cl471_wayformer_training/remote/ssh142.py'
ref=r/'observe_r2.sh'
def event(name,value):
 with (r/'milestones.jsonl').open('a',encoding='utf8') as f: f.write(json.dumps({'event':name,**value})+'\n')
 print(name,json.dumps(value),flush=True)
def main():
 seen={json.loads(line)['event'] for line in (r/'milestones.jsonl').read_text().splitlines()} if (r/'milestones.jsonl').exists() else set()
 while True:
  run=subprocess.run([sys.executable,'-B',str(wrapper),'10.2.15.142','--script',str(ref),'--timeout','75'],capture_output=True)
  raw=run.stdout.decode('utf8','replace')
  ids=re.findall(r'\[ssh_log\] #(\d+) host=10\.2\.15\.142 rc=(\S+)',raw)
  try:
   if not ids or ids[-1][1]!='0': raise ValueError('remote unavailable')
   snap=json.loads(next(row[4:] for row in raw.splitlines() if row.startswith('OBS ')))
  except (ValueError,StopIteration):
   if 'disconnect' not in seen: event('disconnect',dict(wrapper=ids[-1] if ids else None,detail=raw[-400:]));seen.add('disconnect')
   time.sleep(60); continue
  seen.discard('disconnect')
  identity=dict(ssh=int(ids[-1][0]),time=snap['time'])
  if snap.get('first_step') and 'progress' not in seen:
   event('progress',dict(**identity,first=snap['first_step'],latest=snap['last_step'],child=snap['training']['pid'],live=snap['training_live']))
   seen.add('progress')
  rows=snap['completed']
  if rows and 'first_receipt' not in seen:
   first=rows[0]
   if first['epoch']==1 and first['replica_exists'] and len(first['receipts'])==2 and first['receipts'][0]['sha256']==first['receipts'][1]['sha256']:
    event('first_receipt',dict(**identity,publication=first));seen.add('first_receipt')
  if snap.get('terminal') is not None or snap.get('runner_live') is False:
   with (r/'terminal_observation.json').open('x',encoding='utf8') as f:json.dump(snap,f,indent=2)
   event('terminal',dict(**identity,terminal=snap.get('terminal'),epochs=len(rows),child_live=snap.get('training_live')))
   return
  time.sleep(60 if 'first_receipt' not in seen else 600)
if __name__=='__main__':main()
