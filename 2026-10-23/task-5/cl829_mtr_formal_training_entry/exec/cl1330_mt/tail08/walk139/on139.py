"""Test only, for the real interpreter of 139. Runs inside one new folder of this task; never opens a real run folder and never asks the
card. on139.py TOP -> every step appends to TOP/RESULT; the last line is FINISHED <failures>"""
import sys,os,time,subprocess,signal
from pathlib import Path
from common import *
top=Path(sys.argv[1])
assert sys.platform=='linux' and Path(sys.executable)==Path(PY) and top.name.startswith('MT_CL1330_08B_WALK_') and top.parent==Path('/home/thsxw') and top.resolve()==top
os.umask(0o077);out=(top/'RESULT').open('x',buffering=1);bad=0
def say(*a):print(*a,file=out,flush=True)
ENV=dict(HOME='/home/thsxw',PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',PYTHONNOUSERSITE='1',CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONPATH=str(W/'linux'))
def step(name,args,want=0,stdin='',limit=150):
    global bad;t=time.time()
    try:
        p=subprocess.run([PY,'-B',*map(str,args)],cwd=top,capture_output=True,text=True,timeout=limit,env=ENV,input=stdin);rc,text=p.returncode,p.stdout+(('\nSTDERR '+p.stderr[-1800:]) if p.stderr else '')
    except subprocess.TimeoutExpired as e:
        # Nothing may stay behind on the host: end everything this walk started (its own process group and its own tmux servers), then stop.
        say('STEP',name,'passed its limit of',limit,'seconds; the walk stops here');say((e.stdout or b'').decode('utf-8','replace')[-3000:])
        for s in top.glob('w/*/t'):subprocess.run(['/usr/bin/tmux','-S',str(s),'kill-server'],capture_output=True)
        say('FINISHED','stopped');signal.signal(signal.SIGTERM,signal.SIG_IGN);os.killpg(os.getpgrp(),signal.SIGTERM);time.sleep(1);sys.exit(1)
    bad+=rc!=want;say('STEP',name,'rc',rc,'want',want,'seconds',round(time.time()-t,1));say(text.rstrip());return rc==want
def host(name,scenario):return step('build '+name,[W/'fixture.py',top/'w'/name,'small',scenario]) and step('pack '+name,[W/'pack08b.py',top/'w'/name])
say('INTERPRETER',sys.version.replace('\n',' '),sys.executable,sha(Path(PY).resolve().read_bytes()));say('UID',os.getuid(),'HOST',os.uname().nodename)
try:
    step('compile',[W/'compile310.py']);step('processes',[W/'procs.py',top/'procs']);step('panes',[W/'panes.py',top/'panes'])
    if host('one','gpu'):
        say('SAMPLE parent.log of the synthetic stop exactly as this interpreter wrote it');say((top/'w/one/h/MT139-CL1311-08-a01/parent.log').read_text()+'END SAMPLE')
        step('08B one',[W/'run08b.py',top/'w/one'])
        # The refusals that need no other host. The results of the first run are moved aside, nothing is deleted.
        q=top/'w/one/first';q.mkdir()
        for n in ('MT139-CL1311-08-a01.CL1330_08B','MT_CL1330_08B'):os.rename(top/'w/one/h'/n,q/n)
        step('cases',[W/'cases08b.py',top/'w/one',0,1],stdin='\n'.join(('a card is visible','one program byte changed','unlisted program','common stop in the job','ticket names another classification','parent still alive','second start','diagnostic rewritten later, same bytes')))
except BaseException as e:bad+=1;say('STOPPED',type(e).__name__,str(e)[:300])
say('FINISHED',bad)
