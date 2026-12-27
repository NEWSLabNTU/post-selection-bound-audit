"""Test only, for the real interpreter of 139. Runs inside one new folder of this task and never touches the real run folders.
python on139.py ROOTBASE  -> every step appends to ROOTBASE/RESULT; the last line is FINISHED <failures>"""
import sys,os,json,time,subprocess,re
from pathlib import Path
top=Path(sys.argv[1]).resolve();W=Path(__file__).resolve().parent
sys.path.insert(0,str(W))
from common import *
assert LINUX and Path(sys.executable)==Path(PY) and top.name.startswith('MT_CL1330_08B_WALK_') and top.parent==Path('/home/thsxw')
out=(top/'RESULT').open('x',buffering=1);bad=0
def say(*a):print(*a,file=out,flush=True)
def step(name,args,want=0,show=None,limit=200):
    global bad;t=time.time()
    try:
        p=subprocess.run([PY,'-B',*map(str,args)],cwd=top,capture_output=True,text=True,timeout=limit,env=dict(HOME='/home/thsxw',PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',PYTHONNOUSERSITE='1',CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
        rc,text=p.returncode,p.stdout+(('\nSTDERR '+p.stderr[-1500:]) if p.stderr else '')
    except subprocess.TimeoutExpired:rc,text='timeout',''
    bad+=rc!=want
    say('STEP',name,'rc',rc,'seconds',round(time.time()-t,1));say(text if show is None else show(text));return text
def foreign(root):
    """No program or record of the synthetic host may name a real run folder."""
    hits=[]
    for p in root.rglob('*'):
        if not p.is_file() or p.suffix=='.npz' or p.is_symlink():continue
        t=p.read_bytes().decode('utf-8','replace')
        for m in re.finditer(r'/(?:home/thsxw|mnt/wd/thsxw|var/tmp)(?:/[A-Za-z0-9_.-]+){0,2}',t):
            if not (m[0].startswith(str(top)) or t[m.start():].startswith(REAL_RUNTIME) or m[0]=='/home/thsxw' and t[m.start():].startswith(str(top))):hits.append((str(p.relative_to(root)),t[m.start():m.start()+90]))
    return hits
say('INTERPRETER',sys.version.replace('\n',' '),sys.executable,sha(Path(PY).resolve().read_bytes()));say('UID',os.getuid(),'HOST',os.uname().nodename)
def build(name,mode,scenario):
    step('build '+name,[W/'fixture.py',top/'w'/name,mode,scenario]);step('pack '+name,[W/'pack08b.py',top/'w'/name])
try:
    build('one','small','gpu')
    say('SAMPLE parent.log of the synthetic stop, as this interpreter wrote it');say((top/'w/one/h/MT139-CL1311-08-a01/parent.log').read_text());say('END SAMPLE')
    h=foreign(top/'w/one');say('FOREIGN',len(h),h[:5]);bad+=bool(h)
    step('08B one',[W/'run08b.py',top/'w/one'])
    for x in ('driver','diag','stage','produce','clean'):
        build(x,'small',x);step('08B '+x,[W/'run08b.py',top/'w'/x])
    step('against the original closing',[W/'compare_clean.py',top/'w/clean',top/'w/one'])
    build('cases','small','gpu');step('cases',[W/'cases08b.py',top/'w/cases',0,1])
    build('full','full','gpu');build('fullclean','full','clean');step('08B full',[W/'run08b.py',top/'w/full']);step('full against the original closing',[W/'compare_clean.py',top/'w/fullclean',top/'w/full'])
except BaseException as e:
    bad+=1;say('STOPPED',type(e).__name__,str(e)[:300])
say('FINISHED',bad)
