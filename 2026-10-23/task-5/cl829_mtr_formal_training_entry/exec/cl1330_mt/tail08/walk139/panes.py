"""Test only. Does a job live on under the real tmux when its shell has left the terminal? One private server, three short jobs. panes.py FOLDER"""
import sys,subprocess,time
from pathlib import Path
top=Path(sys.argv[1]);top.mkdir();sock=top/'t';bad=0
FORMS=dict(all_three_left='exec </dev/null >r 2>e;sleep 2;echo done >EXIT',input_kept='exec >r 2>e;sleep 2;echo done >EXIT',output_kept='exec </dev/null;sleep 2 >r 2>e;echo done >EXIT')
for n,text in FORMS.items():
    d=top/n;d.mkdir();(d/'job.sh').write_text('cd '+str(d)+'\n'+text+'\n')
    p=subprocess.run(['/usr/bin/tmux','-S',str(sock),'-f','/dev/null','new-session','-d','-s',n,'-c',str(d),'/bin/bash','--noprofile','--norc',str(d/'job.sh')],capture_output=True,text=True)
    print('start',n,p.returncode,p.stderr.strip())
time.sleep(5)
for n in FORMS:
    done=(top/n/'EXIT').exists();want=None if n=='all_three_left' else True;bad+=want is not None and done!=want
    print('INFO' if want is None else 'PASS' if done==want else 'FAIL',n,'| reached its end',done,'| want',want)
p=subprocess.run(['/usr/bin/tmux','-S',str(sock),'ls'],capture_output=True,text=True);print('left over:',p.stdout.strip() or 'nothing',p.stderr.strip())
print('failures',bad);sys.exit(bool(bad))
