from pathlib import Path
import subprocess,sys,json
root=Path(__file__).absolute().parent;r=root/'results';r.mkdir(exist_ok=True)
def stage(name):
    with (r/'pipeline.log').open('a') as log:
        subprocess.run([sys.executable,'-u',str(root/name)],stdout=log,stderr=subprocess.STDOUT,check=True)
def phase(s):(r/'phase.json').write_text(json.dumps(dict(phase=s)))
def workers(s):
    processes=[]
    for i in range(3):
        log=(r/(s+'_'+str(i)+'.log')).open('a');processes.append(subprocess.Popen([sys.executable,'-u',str(root/'worker.py'),'--stage',s,'--worker',str(i)],stdout=log,stderr=subprocess.STDOUT))
    assert all(p.wait()==0 for p in processes)
phase('preflight');stage('preflight.py');phase('inner_training');workers('inner');stage('choose.py');phase('outer_refit');workers('refit')
phase('report_and_audit');stage('report.py');stage('audit.py');stage('write_report.py');phase('complete');print('ALL_LISTWISE_EXPERIMENTS_COMPLETE',flush=True)
