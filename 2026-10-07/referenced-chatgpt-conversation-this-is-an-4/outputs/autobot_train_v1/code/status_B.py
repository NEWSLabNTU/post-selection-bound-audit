import os,json,time,socket
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
with (N/'logs/pids_r3.jsonl').open('a') as f:f.write(json.dumps(dict(pid=os.getpid(),label='status_readonly',argv=['status'],utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))+'\n')
for filename in ['STOPPED.json','TESTS_FAILED.json','tests/SMOKE_LEDGER.json','tests/ALL_PASS.json','B1_RESULT.json','B_COMPLETE.json','C/COMPLETE.json']:
 p=N/filename
 if p.exists():
  value=json.loads(p.read_text())
  if filename=='B1_RESULT.json':value={k:value[k] for k in ['pass_','utc','free']}
  print(filename,json.dumps(value,ensure_ascii=False))
if not (N/'STOPPED.json').exists() and not (N/'B1_RESULT.json').exists():
 (N/'PROGRESS.md').write_text('# 阶段B授权已登记\n\n'+time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())+' UTC\n\n正在执行辅助执行器恢复/监控分支验证。累计配额与PID见tests/SMOKE_LEDGER.json及logs/pids_r3.jsonl。正式训练必须等全部分支通过与B1通过；尚未开始正式训练。主进程见MASTER_PID.json。\n')
print('PROGRESS', (N/'PROGRESS.md').read_text())
for f in ['master_r3.log','tests_entry_0.log']:
 p=N/'logs'/f
 if p.exists():print('TAIL',f,'\n'.join(p.read_text(errors='replace').splitlines()[-12:]))
