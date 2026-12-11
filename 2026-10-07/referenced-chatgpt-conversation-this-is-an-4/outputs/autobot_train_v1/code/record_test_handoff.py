import os,socket,sys,time,json,hashlib
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
sys.path.insert(0,str(N/'code_r3'));from common import register,utc,put,freeze,rows
register(os.getpid(),'record_test_handoff',sys.argv)
r=json.loads((N/'tests/ALL_PASS.json').read_text());ledger=r['gpu_ledger'];b1=json.loads((N/'B1_RESULT.json').read_text());assert freeze()==r['executor_sha256']
# Supplement the dry startup-command evidence without changing the tested executor.
import tests,master
backups=sorted((N/'interruptions_r3').glob('case_e_*'));assert len(backups)==1 and backups[0].stat().st_mode&0o222==0
fresh=N/'tests/case_e_startup_dry';assert not fresh.exists()
smoke=tests.plan('case_e_dry',fresh,16,False);formal=master.argv('autobot',None,N/'runs/case_e_restart_dry')
assert '--resume' not in smoke['commands'][0]['argv'] and '--resume' not in formal
assert smoke['commands'][0]['argv'][smoke['commands'][0]['argv'].index('--epochs')+1]=='16'
assert formal[formal.index('--epochs')+1]=='100'
put(N/'tests/e_STARTUP_COMMAND_EVIDENCE.json',dict(scene_backup=str(backups[0]),scene_readonly=True,smoke_startup=smoke,formal_fresh_startup=formal,executed=False,receipt_utc=utc(),supplement_after_initial_all_pass=True))
text='\n\n## 阶段B启动交接补记\n\n补记时间（UTC）：'+utc()+'\n\n'
text+='11个恢复/监控分支全部通过：'+r['utc']+'；执行器版本SHA未改变。7次GPU启动累计'+str(round(sum(x['seconds'] for x in ledger),3))+'秒，未超过8次/900秒。正式B1通过时间：'+b1['utc']+'，可用磁盘'+str(b1['free'])+'字节。\n\n'
text+='实际记录顺序偏离：ALL_PASS.json在开训前存在，但主report.md正文在正式训练开始之后才同步本节。所有测试与代码冻结的证据早于B1，不把补记时间冒称为开训前。本节同时补存e分支的干运行启动命令及只读现场证据，没有再启动GPU、没有修改执行器。\n\n'
text+='当前在运行AutoBot正式训练；后续4次串行运行，全部成功后由同一服务器驱动继续C。指标数值不写在进度汇报。\n'
with (N/'report.md').open('a') as f:f.write(text)
for run in (N/'runs').glob('*'):
 if run.is_dir():print('FORMAL_STATUS',run.name,len(rows(run/'order.jsonl')),'epochs complete')
print('HANDOFF_RECORDED',r['utc'],sum(x['seconds'] for x in ledger))
