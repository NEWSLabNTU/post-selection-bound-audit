"""B1 08. Original two long-lived lanes, one ordered batch in flight."""
import select,time,contextlib
from full60 import *
from link22 import phase
from cl1306_keyan10.dense import storage as st

def send(f,obj):
    b=encode(obj)+b'\n'
    need(len(b)<=4096 and f.write(b)==len(b));f.flush()
def receive(f):
    z=f.readline(4097)
    need(0<len(z)<=4096 and z.endswith(b'\n'))
    return json.loads(z)
def assigned(ctrl,plan):
    # Called once after the model is loaded. A lane with no rows in a
    # particular range still participates in the same barrier.
    out=os.fdopen(ctrl.meta['barrier'],'wb',buffering=0)
    with out:
        cursor=0
        for j,(first,end,_,_) in enumerate(ctrl.ticket['ranges']):
            need(receive(sys.stdin.buffer)==[ctrl.b.th,j,'go'])
            stable()
            for e in plan[first:end]:
                if e[4]==ctrl.card:yield e
            delta=ctrl.receipts[cursor:]
            need([x['placement'][0] for x in delta]==[e[0] for e in plan[first:end] if e[4]==ctrl.card])
            cursor=len(ctrl.receipts)
            send(out,[ctrl.b.th,j,ctrl.lane,cursor,st.digest(ctrl.receipts)])
        need(receive(sys.stdin.buffer)==[ctrl.b.th,len(ctrl.ticket['ranges']),'closed'])
def helper(th,mode,arg):
    stable()
    t=check_ticket(th)
    manifest=doc(CODE/'MANIFEST.B1',t['manifest'])
    for name in ('keeper22.py','full60.py','batch08.py'):read(CODE/name,manifest[name])
    return subprocess.Popen([PY,'-I','-B',str(CODE/'keeper22.py'),mode,th,str(arg)],
      stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,cwd=AREA,close_fds=True,
      env=dict(PATH='/usr/bin:/bin',HOME=str(AREA),TMPDIR=str(AREA),LANG='C.UTF-8',CUDA_VISIBLE_DEVICES=''))
def blocked(active):
    stable()
    for proc,w in active:need(proc.poll() is None and doc(w/'spawn')['pid']==proc.pid)
def barrier(active,th,j):
    waiting={p.pipe:j0 for j0,(p,_) in enumerate(active)}
    answers={}
    while waiting:
        ready,_,_=select.select(list(waiting),[],[])
        for f in ready:
            lane=waiting.pop(f);v=receive(f)
            need(v[:3]==[th,j,lane] and len(v)==5)
            answers[lane]=v
    blocked(active)
    return answers
def prepare(b,active,j,answers):
    t=b.T
    first,end,total,rounded=t['ranges'][j]
    subset={};phases=[]
    for lane,(p,w) in enumerate(active):
        sp=doc(w/'spawn')
        need(sp['card']==UUID[lane] and sp['ticket']==b.th and sp['manifest']==b.mh)
        need(sp['parent']==os.getpid() and sp==doc(w/'entered')['meta'])
        seq=[x for x in t['entries'][:end] if x[3]==UUID[lane]]
        lines=read(w/'windows') if seq else b''
        rows=[json.loads(x) for x in lines.splitlines()]
        need(answers[lane][3:]==[len(seq),st.digest(rows)])
        need(lines==b''.join(encode(x)+b'\n' for x in rows))
        for e,row in zip(seq,rows,strict=True):
            need(row==dict(placement=e,seed=S,assignment=t['assignment'],sha256=pin(row['sha256'])))
            if e[0]>=first:subset[e[0]]=row
        v=phase(w,sp,S,t,'actual',0) if seq else doc(w/'after_load')
        need(v['uuid']==UUID[lane] and v['pid']==p.pid)
        phases.append([UUID[lane],sha(encode(sp)),sha(encode(v))])
    rows=[subset[i] for i in range(first,end)]
    states=[ident(window(i),t['entries'][i][2]*RAW) for i in range(first,end)]
    need(sum(a[2] for a in states)==total and len(set(tuple(a[:2]) for a in states))==len(states))
    need(sum(window(i).stat().st_blocks*512 for i in range(first,end))<=LOCAL)
    event=dict(part=j,ticket=b.th,rows=rows,phases=phases,signatures=states)
    save(loc(j,'.ready'),event)
    return event
def release(b,active,j,event,proof,rc):
    # No path from a journal or remote manifest is used for deletion.
    need(rc==0 and proof['part']==j)
    r=doc(loc(j,'.verified'),pin(proof['verified']))['body']
    need(r['ready']==sha(encode(event)) and r['sha256']==proof['sha256'])
    need(r['index']==record(b.T,b.th,j,event['rows'],event['phases']) and r['source']==event['signatures'])
    need(r['nas']==str(R/loc(j,'.sealed').name))
    q=R/loc(j,'.sealed').name
    domain();need(ident(q,r['size'],True)==r['remote'])
    first,end,_,_=b.T['ranges'][j]
    targets=[(window(i),a) for i,a in zip(range(first,end),event['signatures'],strict=True)]
    targets.append((loc(j,'.sealed'),r['local']))
    need([BASE.stat().st_dev,BASE.stat().st_ino]==b.T['roots'][1] and AREA.resolve()==AREA)
    for p,a in targets:need(ident(p)==a)
    blocked(active)
    commit=dict(ticket=b.th,part=j,rc=rc,verified=proof['verified'],index=r['ready'],archive=r['sha256'])
    exit_rec=doc(loc(j,'.exit'))
    need(exit_rec['rc']==0 and exit_rec['output']==sha(encode(proof)))
    commit.update(helper=sha(encode(exit_rec)),remote=r['remote'])
    need(ident(q,r['size'],True)==commit['remote'])
    save(loc(j,'.release-intent'),commit)
    for p,a in targets:
        blocked(active)
        need(ident(p)==a and ident(q,r['size'],True)==commit['remote'])
        p.unlink()
    fsyncdir(BASE);fsyncdir(AREA)
    need(not any(os.path.lexists(p) for p,_ in targets))
    save(loc(j,'.released'),commit)
def coordinate(b,active):
    need(len(active)==2)
    t=b.T
    for j in range(len(t['ranges'])):
        blocked(active)
        capacity(t,j,True)
        for p,_ in active:send(p.stdin,[b.th,j,'go'])
        answers=barrier(active,b.th,j)
        event=prepare(b,active,j,answers)
        blocked(active)
        task=helper(b.th,'seal',j)
        proof,_=task.communicate()
        save(loc(j,'.exit'),dict(pid=task.pid,rc=task.returncode,output=sha(proof),at=b.now()))
        need(task.returncode==0)
        release(b,active,j,event,json.loads(proof),task.returncode)
    for p,_ in active:send(p.stdin,[b.th,len(t['ranges']),'closed'])

@contextlib.contextmanager
def source(ctrl):
    task=helper(ctrl.b.th,'close','all')
    try:
        yield task.stdout
        need(task.stdout.read(1)==b'')
    finally:
        task.stdout.close()
        rc=task.wait()
        save(AREA/'close.exit',dict(pid=task.pid,rc=rc,at=ctrl.b.now()))
    need(rc==0)
    ctrl.catalogue=sha(read(AREA/'catalogue'))
@contextlib.contextmanager
def section(stream,length):
    before=stream.consumed
    yield stream
    need(stream.consumed-before==length)
class Counted:
    def __init__(self,fd):self.fd=fd;self.consumed=0
    def read(self,n):
        data=self.fd.read(n)
        self.consumed+=len(data)
        return data
