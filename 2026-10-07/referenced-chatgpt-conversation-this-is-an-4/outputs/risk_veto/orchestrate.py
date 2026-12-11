from common import *
import subprocess,time
def single(script):
    write(RESULT/'phase.json',dict(phase=script));subprocess.run([sys.executable,str(ROOT/script)],check=True)
def parallel(script,stage=None):
    write(RESULT/'phase.json',dict(phase=script,stage=stage));jobs=[];handles=[]
    for w in range(3):
        q=RESULT/(script.replace('.py','')+'_'+str(stage)+'_'+str(w)+'.log');q.parent.mkdir(parents=True,exist_ok=True);h=q.open('a');handles.append(h)
        args=[sys.executable,'-u',str(ROOT/script),'--worker',str(w)]
        if stage:args+=['--stage',stage]
        jobs.append(subprocess.Popen(args,stdout=h,stderr=subprocess.STDOUT))
    for j in jobs:
        code=j.wait()
        if code:raise RuntimeError('worker failed '+str(code))
    for h in handles:h.close()
def main():
    RESULT.mkdir(parents=True,exist_ok=True);single('preflight.py');parallel('motion_features.py');single('motion_features.py');parallel('worker.py','deep');single('choose.py');parallel('worker.py','calibration');single('calibrate.py');parallel('worker.py','outer');single('report.py');single('audit.py');write(RESULT/'phase.json',dict(phase='complete'));print('COMPLETE',flush=True)
if __name__=='__main__':main()
