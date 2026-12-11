"""Commit fixed50-attempt batch boundaries. No outcome-dependent queue replacement."""
import os,sys,subprocess,time,concurrent.futures
from common import *

def execute(script,*args,log):
 with open(log,'a') as f:subprocess.run([sys.executable,str(ROOT/script),*[str(x) for x in args]],check=True,stdout=f,stderr=subprocess.STDOUT,env=dict(os.environ,OMP_NUM_THREADS='1',MKL_NUM_THREADS='1'))

def summarize(queue,end):
 sys.path.insert(0,str(ROOT.parent/'wf_risk_cd_v2'));from d_rules import closed_episodes
 rows=[read(ROOT/'gains'/q['scene_id']/'complete.json') for q in queue[:end]];positive=[q for q,row in zip(queue[:end],rows) if row.get('selected_dangerous')];progress={};finished=set()
 for q in queue[:end]:progress[q['group']]=max(progress.get(q['group'],-1),q['seed_timestamp_us'])
 for g in progress:
  if not any(q['group']==g for q in queue[end:]):finished.add(g)
 episodes=closed_episodes(positive,progress,finished);passed=[r for r in rows if r['status']=='passed'];policies=[p for r in passed for p in r['policies']];closed=[e for e in episodes if e['closed']]
 write(ROOT/'results/progress.json',dict(attempted_scenes=end,total_queue=len(queue),passed_scenes=len(passed),technical_or_frontend_failures=len(rows)-len(passed),selected_dangerous_scenes=len(positive),selected_dangerous_recordings=len({q['group'] for q in positive}),closed_operational_episodes=len(closed),episodes=episodes,rows=rows,complete=False,confirmation_used=False,not_natural_distribution_performance=True,unknown_actions_never_zero=True,episode_definition_not_statistical_independence=True,operational_closure_conditioned_on_observed_windows=True));return len(closed)

def main():
 register();assert read(ROOT/'teacher_manifest.json')['passed'] and read(ROOT/'transfer_complete.json')['passed'] and read(ROOT/'C_GATE.json')['passed'];queue=read(ROOT/'D_preparation/queue.json');plan=read(ROOT/'plan.json');assert len(queue)==453
 if (ROOT/'results/complete.json').exists():print('ALREADY_COMPLETE');return
 logdir=ROOT/'logs';logdir.mkdir(exist_ok=True);start=read(ROOT/'results/progress.json')['attempted_scenes'] if (ROOT/'results/progress.json').exists() else 0;assert start%50==0 or start==len(queue)
 reason=None
 for begin in range(start,len(queue),50):
  end=min(begin+50,len(queue))
  if time.strftime('%Y-%m-%d',time.gmtime())>='2026-11-15':reason='predeclared_deadline';break
  for mode in ['WF','SF']:
   with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    list(pool.map(lambda offset:execute('native.py',mode,begin,end,4,offset,log=logdir/f'native_{mode}_{begin}_{offset}.log'),range(4)))
  assert any(read(ROOT/'native/WF'/q['scene_id']/'complete.json')['status']=='passed' for q in queue[begin:end]),'All WF extraction failed; stop for implementation/environment audit, never label this as scientific pool exhaustion'
  execute('frontend.py',begin,end,log=logdir/f'features_{begin}.log');execute('screen.py',begin,end,log=logdir/f'gpu_{begin}.log');n=summarize(queue,end);print('BATCH_COMMITTED',end,'CLOSED_NEW_EPISODES',n,flush=True)
  if n>=5:reason='five_closed_new_operational_ADE_harm_episodes';break
  if end==len(queue):reason='frozen_development_queue_exhausted';break
 if reason:
  result=read(ROOT/'results/progress.json');result.update(complete=True,stopping_reason=reason,stopped_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),unused_remaining_windows=len(queue)-result['attempted_scenes'],new_risk_training_performed=False,confirmation_opened=False);write(ROOT/'results/complete.json',result);print('D_COMPLETE',reason,flush=True)
if __name__=='__main__':main()
