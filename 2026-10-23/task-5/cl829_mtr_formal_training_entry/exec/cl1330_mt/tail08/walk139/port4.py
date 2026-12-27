"""Brings the 139 copies to b08_r3 / ocert_r4 and applies the readers' findings about the kit. Pairs for run08b.py and cases08b.py are taken from walk/fix_s.py and fix_t.py."""
import sys,re
from pathlib import Path
from edit_lib import edit,W
sys.path.insert(0,str(W.parent/'walk'))
import ast
def pairs(script,name):
    """The literal pairs that a fix script applied to walk/<name>."""
    tree=ast.parse((W.parent/'walk'/script).read_text(encoding='utf-8'));out=[]
    for c in ast.walk(tree):
        if isinstance(c,ast.Call) and getattr(c.func,'id','')=='edit' and ast.unparse(c.args[0])==f"W / '{name}'":out+=[ast.literal_eval(a) for a in c.args[1:]]
    assert out;return out
if __name__=='__main__':
    edit('run08b.py',*pairs('fix_s.py','run08b.py'),
      ("    z,rc,out,err=collect(tk,impl)\n","""    # The real tmux returns at once; wait for the job it holds.
    for _ in range(240):
        if not JOB.exists() or (JOB/'EXIT').exists():break
        time.sleep(.25)
    z,rc,out,err=collect(tk,impl)
"""))
    c=pairs('fix_s.py','cases08b.py');edit('cases08b.py',*c,*pairs('fix_t.py','cases08b.py'))
    edit('pack08b.py',("B08=TAIL/'b08_r2'","B08=TAIL/'b08_r3'"),
      ("  tmux='case \"$1\" in has-session) exit 1;; new-session) [ -e \"${0%/bin/tmux}/no_job\" ] && exit 0; while [ $# -gt 0 ] && [ \"$1\" != -c ]; do shift; done; cd \"$2\"; shift 2; exec \"$@\" ;; esac')",
       "  # The real program with a server of its own whose socket lies in this synthetic host. It ends with its last job.\n  tmux=f'exec /usr/bin/tmux -S {root}/t -f /dev/null \"$@\"')"))
    edit('compile310.py',("T/'b08_r2'/n","T/'b08_r3'/n"),("'receive08b.py')]","'receive08b.py','wire08b.py')]"),("'ocert08_r3':sorted((T/'ocert08_r3')","'ocert08_r4':sorted((T/'ocert08_r4')"),("'ocert07_r3':sorted((T/'ocert07_r3')","'ocert07_r4':sorted((T/'ocert07_r4')"),
      ("'compare_clean.py','on139.py')","'compare_clean.py','on139.py','procs.py','panes.py')"))
    edit('procs.py',("str(TAIL/'ocert07_r3'),str(TAIL/'b08_r2')","str(TAIL/'ocert07_r4'),str(TAIL/'b08_r3')"))
    edit('pack_kit.py',("str(TAIL/'b08_r2')","str(TAIL/'b08_r3')"),("add(TAIL/'b08_r2'/n)","add(TAIL/'b08_r3'/n)"),("('ocert08_r3','ocert07_r3')","('ocert08_r4','ocert07_r4')"),("'procs','compile310'","'procs','panes','compile310'"))
    edit('send139.py',("-gt 50000000000","-gt 60000000000"))
    edit('on139.py',("import sys,os,time,subprocess\n","import sys,os,time,subprocess,signal\n"),
      ("    except subprocess.TimeoutExpired:rc,text='timeout',''\n","""    except subprocess.TimeoutExpired as e:
        # Nothing may stay behind on the host: end everything this walk started (its own process group and its own tmux servers), then stop.
        say('STEP',name,'passed its limit of',limit,'seconds; the walk stops here');say((e.stdout or b'').decode('utf-8','replace')[-3000:])
        for s in top.glob('w/*/t'):subprocess.run(['/usr/bin/tmux','-S',str(s),'kill-server'],capture_output=True)
        say('FINISHED','stopped');signal.signal(signal.SIGTERM,signal.SIG_IGN);os.killpg(os.getpgrp(),signal.SIGTERM);time.sleep(1);sys.exit(1)
"""),
      ("step('processes',[W/'procs.py',top/'procs'])","step('processes',[W/'procs.py',top/'procs']);step('panes',[W/'panes.py',top/'panes'])"))
    (W/'panes.py').write_text('''"""Test only. Does a job live on under the real tmux when its shell has left the terminal? One private server, three short jobs. panes.py FOLDER"""
import sys,subprocess,time
from pathlib import Path
top=Path(sys.argv[1]);top.mkdir();sock=top/'t';bad=0
FORMS=dict(all_three_left='exec </dev/null >r 2>e;sleep 2;echo done >EXIT',input_kept='exec >r 2>e;sleep 2;echo done >EXIT',output_kept='exec </dev/null;sleep 2 >r 2>e;echo done >EXIT')
for n,text in FORMS.items():
    d=top/n;d.mkdir();(d/'job.sh').write_text('cd '+str(d)+'\\n'+text+'\\n')
    p=subprocess.run(['/usr/bin/tmux','-S',str(sock),'-f','/dev/null','new-session','-d','-s',n,'-c',str(d),'/bin/bash','--noprofile','--norc',str(d/'job.sh')],capture_output=True,text=True)
    print('start',n,p.returncode,p.stderr.strip())
time.sleep(5)
for n in FORMS:
    done=(top/n/'EXIT').exists();want=None if n=='all_three_left' else True;bad+=want is not None and done!=want
    print('INFO' if want is None else 'PASS' if done==want else 'FAIL',n,'| reached its end',done,'| want',want)
p=subprocess.run(['/usr/bin/tmux','-S',str(sock),'ls'],capture_output=True,text=True);print('left over:',p.stdout.strip() or 'nothing',p.stderr.strip())
print('failures',bad);sys.exit(bool(bad))
''',encoding='utf-8',newline='\n')
    print('ok')
