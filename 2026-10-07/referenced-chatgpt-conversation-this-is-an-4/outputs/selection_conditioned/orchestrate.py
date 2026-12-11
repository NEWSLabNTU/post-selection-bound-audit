from core import *
import subprocess,time
def one(script,args=[]):
    write(RESULT/'phase.json',dict(phase=script,args=args,time=time.time(),contract=contract()));subprocess.run([sys.executable,'-u',str(ROOT/script)]+args,check=True)
def parallel(script,stage):
    write(RESULT/'phase.json',dict(phase=script,stage=stage,time=time.time(),contract=contract()));jobs=[];handles=[]
    for w in range(3):
        p=RESULT/(script.replace('.py','')+'_'+stage+'_'+str(w)+'.log');p.parent.mkdir(parents=True,exist_ok=True);h=p.open('a');handles.append(h);jobs.append(subprocess.Popen([sys.executable,'-u',str(ROOT/script),'--stage',stage,'--worker',str(w)],stdout=h,stderr=subprocess.STDOUT))
    failed=[]
    for i,j in enumerate(jobs):
        code=j.wait()
        if code:failed.append((i,code))
    for h in handles:h.close()
    if failed:raise RuntimeError('workers failed '+str(failed))
def main():
    RESULT.mkdir(parents=True,exist_ok=True);reg=read(ROOT/'REGISTRATION_MANIFEST.json');assert all(sha(ROOT/n)==h for n,h in reg['files'].items()) and reg['contract']==contract()
    one('tests.py');parallel('policy.py','donors');one('policy.py',['--stage','features']);parallel('policy.py','policies');parallel('worker.py','deep');one('choose.py');parallel('worker.py','calibration');one('calibrate.py');parallel('worker.py','outer');one('report.py');one('audit.py');write(RESULT/'phase.json',dict(phase='complete',contract=contract()));print('EXPERIMENT_COMPLETE',flush=True)
if __name__=='__main__':main()
