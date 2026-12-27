"""Test only. The two questions 'has that process ended' and 'does anything still run out of that folder', asked of the real /proc
about this script's own short-lived children. procs.py FOLDER"""
import sys,os,time,types,subprocess
from pathlib import Path
from common import *
top=Path(sys.argv[1]);a,b=top/'run_a/code',top/'run_b/code'
for d in (a,b):d.mkdir(parents=True)
(a/'wait.py').write_text('import time;time.sleep(60)\n');(a/'wait.sh').write_text('sleep 5\n')
s=types.ModuleType('supervisor');s.need=s.read=s.sha=s.enc=None;s.HOME=Path('/home/thsxw');sys.modules['supervisor']=s
sys.path[:0]=[str(TAIL/'ocert07_r4'),str(TAIL/'b08_r3')];import retired,classify08
def tick(p):return int(Path(f'/proc/{p}/stat').read_bytes().rsplit(b')',1)[1].split()[19])
bad=0
def line(name,got,want):
    global bad;bad+=got!=want;print('PASS' if got==want else 'FAIL',name,'| got',got,'| want',want)
line('nothing runs there yet',[retired.running(a),retired.running(b)],[False,False])
for name,cmd in (('python, relative program name',[PY,'-Bsu','code/wait.py','08']),('python, full program name',[PY,'-B',str(a/'wait.py')]),('shell, relative program name',['/bin/bash','code/wait.sh'])):
    p=subprocess.Popen(cmd,cwd=a.parent,stdin=subprocess.DEVNULL);time.sleep(1);t=tick(p.pid)
    line(name+': runs',[retired.gone(p.pid,t),classify08.gone(p.pid,t),retired.running(a),retired.running(b)],[False,False,True,False])
    line(name+': another start time',[retired.gone(p.pid,t+1),classify08.gone(p.pid,t+1)],[True,True])
    p.terminate();time.sleep(.5)
    line(name+': ended, not collected',[retired.gone(p.pid,t),classify08.gone(p.pid,t),retired.running(a)],[True,True,False])
    p.wait();line(name+': ended',[retired.gone(p.pid,t),classify08.gone(p.pid,t),retired.running(a)],[True,True,False])
p=subprocess.Popen(['/usr/bin/tail','-f',str(a/'wait.py')],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL);time.sleep(.3)
line('a viewer of a file there is not a program from there',retired.running(a),False);p.terminate();p.wait()
print('failures',bad);sys.exit(bool(bad))
