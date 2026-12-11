import os,sys,socket,json,hashlib,zipfile,shutil,time,ast
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_train_v1');assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert not (N/'B_AUTHORIZATION.json').exists() and not (N/'tests').exists() and not (N/'code_r3').exists()
before=N/'executor_before_B';before.mkdir()
for p in [N/'code/recovery.py',N/'code/b_driver.py',N/'run_all.sh',N/'launch_plan.md']:shutil.copy2(p,before/p.name)
auth=(N/'B_AUTHORIZATION.txt').read_text();assert auth.startswith('授权阶段 B。')
with zipfile.ZipFile(N/'executor_r3.zip') as z:
 for m in z.infolist():assert (N/m.filename).resolve().is_relative_to((N/'code_r3').resolve())
 z.extractall(N)
for p in (N/'code_r3').glob('*.py'):ast.parse(p.read_text())
f={str(p.relative_to(N)):sha(p) for p in sorted((N/'code_r3').glob('*.py'))}
(N/'EXECUTOR_FREEZE.json').write_text(json.dumps(f,indent=1));(N/'EXECUTOR_VERSIONS.json').write_text(json.dumps(dict(before={p.name:sha(p) for p in before.iterdir()},after=f,phase_A_freeze_unchanged=True),indent=1))
(N/'B_AUTHORIZATION.json').write_text(json.dumps(dict(user_text=auth,city_rule_frozen=True,authorization_sha256=sha(N/'B_AUTHORIZATION.txt'),user_instruction='好的，请执行吧',recorded_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())),ensure_ascii=False,indent=1))
(N/'launch_plan.md').write_text((before/'launch_plan.md').read_text()+'\n\n## 最终授权后的执行器更新\n\n'+auth+'\n\n正式入口改为code_r3/master.py；统一监控common.py、恢复recovery.py、分支tests.py与C认证phase_c.py。冻结impl_v2不变。全部测试通过且执行器SHA一致才重新执行B1并开训。前后版本与SHA已存档。\n')
print('AUTHORIZATION_AND_EXECUTOR_FROZEN',json.dumps(f))
