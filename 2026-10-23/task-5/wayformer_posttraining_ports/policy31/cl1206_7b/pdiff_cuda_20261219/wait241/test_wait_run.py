"""Tests of wait_run.py with stand-ins, in a new folder given as argument. Runs on 241 and reads the live process list once. Starts only its own stub."""
import hashlib,importlib.util,os,sys
from pathlib import Path as P
src,base=P(sys.argv[1]),P(sys.argv[2])
base.mkdir(mode=0o700)
fails=0
def row(name,want,got):
    global fails
    fails+=want!=got
    print('PASS' if want==got else 'FAIL','|',name,'| expected',want,'| observed',got,flush=True)
def fresh(name,stub='echo ran >> ran.txt\n',looks=None,spoil=None):
    spec=importlib.util.spec_from_file_location('w_'+name,src)
    w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
    w.D=base/name;w.ROOT=base/name/'root'
    (w.D/'approved').mkdir(parents=True)
    w.APPROVED={}
    for n,t in (('activate.sh',stub),('stage.py','x\n')):
        (w.D/'approved'/n).write_text(t);w.APPROVED[n]=hashlib.sha256(t.encode()).hexdigest()
    if spoil:(w.D/'approved'/spoil).write_text('changed\n')
    seq=list(looks or [])
    naps=[]
    if looks is not None:w.look=lambda:(seq[0],'look %s'%seq.pop(0))
    w.time=type('T',(),{'sleep':staticmethod(lambda s:naps.append(s))})
    return w,naps
def ran(w):
    f=w.D/'ran.txt'
    return len(f.read_text().splitlines()) if f.exists() else 0
me=os.getpid()
def env(ps,c):
    w,_=fresh('look%d'%len(list(base.iterdir())))
    w.processes=lambda:dict(ps,**{me:'python test'});w.card=lambda:c
    return w.look()[0]
idle={i:'idle' for i in range(10**7,10**7+60)}
a05='python -I -B /x/heldout/HP07-a'+'05.code/entry.py abc'
row('look: nothing left, memory free',True,env(idle,(32607,23,[])))
row('look: a05 still on the card',False,env({**idle,5:a05},(32607,4355,[5])))
row('look: a05 off the card, one process left',False,env({**idle,5:a05},(32607,23,[])))
row('look: bwrap parent of a05 left',False,env({**idle,5:'/usr/bin/bwrap --x '+a05},(32607,23,[])))
row('look: another HP07 attempt runs',False,env({**idle,5:a05.replace('a05','a06')},(32607,23,[])))
row('look: K6 a03 on the CPU does not block',True,env({**idle,5:'python /x/K6-a03.code/entry.py'},(32607,23,[])))
row('look: 7449 MiB free',True,env(idle,(32607,32607-7449,[])))
row('look: 7448 MiB free',False,env(idle,(32607,32607-7448,[])))
row('look: process list too short',False,env({},(32607,23,[])))
w,n=fresh('once',looks=[False,False,True,False,True,True])
row('main: starts after two ready looks in a row',(0,1),(w.main(),ran(w)))
row('main: pauses',[600,600,60,600,60],n)
w2,_=fresh('tmp',looks=[True,True]);w2.D,w2.ROOT,w2.APPROVED=w.D,w.ROOT,w.APPROVED
row('main: second waiter finds the marker',(2,1),(w2.main(),ran(w)))
w,_=fresh('digest',looks=[True,True],spoil='stage.py')
row('main: one changed file, no start, no marker',(2,0,False),(w.main(),ran(w),(w.D/'STARTED').exists()))
w,_=fresh('late',looks=[True,True]);old=w.look
def spoil_late():
    (w.D/'approved/activate.sh').write_text('changed\n');return old()
w.look=spoil_late
row('main: file changed while waiting, no start',(2,0,False),(w.main(),ran(w),(w.D/'STARTED').exists()))
w,_=fresh('root',looks=[True,True]);w.ROOT.mkdir()
row('main: rehearsal folder already there',(2,0,False),(w.main(),ran(w),(w.D/'STARTED').exists()))
w,_=fresh('nonzero',stub='echo ran >> ran.txt\necho why >&2\nexit 7\n',looks=[True,True])
row('main: nonzero exit is kept, not retried',(7,1,'why\n'),(w.main(),ran(w),(w.D/'activate.err').read_text()))
if sys.platform!='win32':
    os.environ['TMUX']='/x,1,0'
    w,_=fresh('tmux',stub="env -i PATH=/usr/bin:/bin tmux -S \"$PWD/t.sock\" -f /dev/null new-session -d -s t 'echo $PPID > inner.txt; sleep 1'\n",looks=[True,True])
    row('main: a detached tmux can be opened from the waiter',0,w.main())
    w,_=fresh('live')
    ready,text=w.look()
    row('live look is complete',True,'scanned=' in text and int(text.split('scanned=')[1].split()[0])>50)
    print('live:',text)
print('RESULT:','PASS' if not fails else 'FAIL','(%d failed)'%fails)
sys.exit(bool(fails))
