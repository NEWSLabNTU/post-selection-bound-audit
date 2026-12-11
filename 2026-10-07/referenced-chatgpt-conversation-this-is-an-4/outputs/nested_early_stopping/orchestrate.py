"""Durable full CPU pipeline; never use outer-test outcomes to alter training."""
from bootstrap import *
import subprocess,time,sys
plan=read(HERE/'plan.json');root=Path(plan['run_root']);root.mkdir(parents=True,exist_ok=True)
def stage(file):
    with (root/'pipeline.log').open('a',encoding='utf-8') as log:
        code=subprocess.run([sys.executable,'-u',str(HERE/file)],stdout=log,stderr=subprocess.STDOUT).returncode
    if code:raise RuntimeError(file+' failed; see pipeline.log')
def workers(file):
    ps=[]
    for w in range(3):
        log=(root/(file+'_'+str(w)+'.log')).open('a',encoding='utf-8')
        ps.append(subprocess.Popen([sys.executable,'-u',str(HERE/file),'--worker',str(w)],stdout=log,stderr=subprocess.STDOUT))
    codes=[p.wait() for p in ps]
    if any(codes):raise RuntimeError(file+' worker failed; see its log')
while not all((root/('motion_progress_'+str(w)+'.json')).exists() and read(root/('motion_progress_'+str(w)+'.json'))['status']=='complete' for w in range(3)):
    time.sleep(5)
stage('features.py');write(root/'phase.json',dict(phase='inner_selector_training'))
workers('selector_worker.py');stage('choose.py');write(root/'phase.json',dict(phase='outer_refit'))
workers('refit_worker.py');stage('report.py');stage('audit.py');stage('write_report.py');write(root/'phase.json',dict(phase='numerical_report_complete'))
print('NESTED_NUMERICAL_PIPELINE_COMPLETE',flush=True)
