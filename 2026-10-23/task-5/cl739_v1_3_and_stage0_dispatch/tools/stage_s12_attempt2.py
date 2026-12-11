from pathlib import Path
import shutil
import subprocess
import sys
import hashlib
import datetime

old=Path(__file__).resolve().parents[1]
new=old/'v1_3_final2/attempt2'
new.mkdir(exist_ok=False)
for d in ['tools','remote','records']:
    (new/d).mkdir()
def copy(name):
    shutil.copyfile(old/name,new/name)
def transform(name,changes):
    s=(old/name).read_bytes().decode()
    for a,b in changes:
        assert a in s,a
        s=s.replace(a,b)
    (new/name).write_bytes(s.encode())
for n in ['V1_3_PACKAGE_CL739_final.tar','FREEZE_RECORD_v1_3.md','remote/run_final.sh','tools/check_s12_scope.py','tools/check_s12_identity.py','tools/test_s12_faults.py','tools/test_cl739_supp11_p34.py','tools/s12_fault.py','tools/session_s12_inventory.py','tools/unpack_s12_logs.py']:
    copy(n)
transform('tools/build_final2.py',[('one second','half the fixed margin'),('published.wait(1.0)','published.wait(KILL_WAIT_S / 2)')])
transform('tools/prepare_s12.py',[('s12_final2','s12_final2b'),('最多等 1 s','最多等 15 s'),('最终部署包第二版 V1_3_PACKAGE','最终部署包第二版（第二次构建）V1_3_PACKAGE')])
for n in ['remote/s12_preflight.sh','remote/status_s12.sh','remote/fetch_s12.sh']:
    transform(n,[('s12_final2','s12_final2b')])
for name in ['build_final2','prepare_s12']:
    subprocess.run([sys.executable,'-B',str(new/'tools'/str(name+'.py'))],check=True)
plan=(old/'ACCEPTANCE_PLAN_CL739_SUPP12.md').read_text(encoding='utf8').split('## SHA-256 before acceptance execution')[0]
plan+='Attempt 2 implements a 15-second bound on publication. All scientific expectations, test cases and checks are identical. Remote namespace s12_final2b. See the first attempt reason and raw outputs in the parent delivery.\n\n## SHA-256 before acceptance execution\n\n'
for n in ['tools/check_s12_scope.py','tools/check_s12_identity.py','tools/s12_fault.py','tools/test_s12_faults.py','remote/s12_preflight.sh','remote/run_s12_final2b.sh','remote/deploy_s12_final2b.sh','tools/test_cl739_supp11_p34.py','tools/session_s12_inventory.py','V1_3_PACKAGE_CL739_final2.tar']:
    plan+=hashlib.sha256((new/n).read_bytes()).hexdigest()+'  '+n+'\n'
(new/'ACCEPTANCE_PLAN_CL739_SUPP12.md').write_bytes(plan.encode())
digest=hashlib.sha256(plan.encode()).hexdigest()
(new/'records/acceptance_plan_digest_s12.txt').write_text(datetime.datetime.now().astimezone().isoformat()+' '+digest+'\n')
print('attempt 2 plan',digest)
