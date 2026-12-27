"""Test only. Refusal cases of 08B on one synthetic host. cases08b.py ROOT PART PARTS
Each case changes one thing, runs the real entry08.py as job.sh does, compares with the expected end and puts everything back."""
import sys,os,json,time,subprocess,stat,shutil
from common import *
root=Path(sys.argv[1]).resolve();part,parts=map(int,sys.argv[2:4]);only=set(map(int,sys.argv[4].split(','))) if len(sys.argv)>4 else None
sys.argv=['x',str(root)]
import run08b as K
T=K.T;H=root/'h';TOP=H/'MT139-CL1311-08-a01';BOX=root/'wd/thsxw/MT139-CL1311-08-a01';BASE=H/'MT139-CL1311-07-a01.CL1330_08';S7=H/'MT139-CL1311-07-a01.CL1330_07B'
OUT,JOB=K.OUT,K.JOB
envv=dict(os.environ,CUDA_VISIBLE_DEVICES='');RUNPY=str(root/'vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python')
def py(args,stdin=b'',env=None):
    p=subprocess.run([RUNPY,'-IB',*args],input=stdin,capture_output=True,env=env or envv)
    return p.returncode,p.stdout.decode(),p.stderr.decode()
def seen():
    rc,out,err=py(['-'],(T.D/'classify08.py').read_bytes());return json.loads(out) if rc==0 else dict(row='STOP',hold_sha=None,text=out)
def put(p,b):
    s=p.stat();os.chmod(p,stat.S_IWRITE|stat.S_IREAD)
    with p.open('r+b') as f:f.seek(0);f.write(b);f.truncate()
    os.utime(p,ns=(s.st_atime_ns,s.st_mtime_ns));os.chmod(p,s.st_mode)
class Change:
    """Puts back every file it touched, with its time."""
    def __init__(self):self.undo=[]
    def write(self,p,b):
        if p.exists():
            old=p.read_bytes();self.undo.append(lambda:put(p,old));put(p,b)
        else:
            p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(b);self.undo.append(lambda:os.remove(p))
    def edit(self,p,f):
        z=json.loads(p.read_bytes());r=f(z);self.write(p,enc(z if r is None else r))
    def away(self,p):
        q=root/'aside';q.mkdir(exist_ok=True);q=q/p.name;os.rename(p,q);self.undo.append(lambda:os.rename(q,p))
    def touch(self,p):
        s=p.stat();os.utime(p,ns=(s.st_atime_ns,time.time_ns()));self.undo.append(lambda:os.utime(p,ns=(s.st_atime_ns,s.st_mtime_ns)))
    def back(self):
        for f in reversed(self.undo):f()
def install(tk,impl,spoil=None):
    JOB.mkdir();files=T.sources()
    files.update({'FILES':T.sums(files),'authority.json':tk})
    if spoil:spoil(files)
    for n,b in files.items():(JOB/n).write_bytes(b)
def start(tk,impl,env=None):
    rc,out,err=py([str(JOB/'entry08.py'),impl,sha(tk)],env=env)
    if not (JOB/'EXIT').exists():
        (JOB/'receipt').write_bytes(out.encode());(JOB/'errors').write_bytes(err.encode());(JOB/'EXIT').write_bytes(b'%d\n'%rc)
    return rc,out.strip().splitlines()[-1] if out.strip() else '',err
def result(rc,last):
    held=json.loads((OUT/'HOLD').read_bytes()) if (OUT/'HOLD').exists() else None
    return dict(rc=rc,last=last.split(' ')[:2] if not last.startswith('SEALED') else ['SEALED','08B'],phase=held and held['phase'],out=OUT.exists(),supplement=(OUT/'SUPPLEMENT').exists())
count=0
def clear(name):
    q=root/'done';q.mkdir(exist_ok=True)
    for p in (OUT,JOB):
        if p.exists():os.rename(p,q/(name.replace(' ','_')+('_out' if p==OUT else '_job')))
NOTHING=dict(phase=None,out=False,supplement=False)
def refused(row):return dict(rc=3,last=['NOT_APPLICABLE',row],**NOTHING)
def held(phase,kind='ValueError'):return dict(rc=1,last=['HELD','RuntimeError'],phase=phase,out=True,supplement=False)
SEALED=dict(rc=0,last=['SEALED','08B'],phase=None,out=True,supplement=True)
D=BOX/'..'/'..'
def diag(k):return TOP/'audit/diagnostics'/f'{k:04}.json'
def ev():  # a window that carries events
    return next(diag(k) for k in range(32) if json.loads(diag(k).read_bytes())['union'])
def flip_count(z):z['counts']['all64'][3]+=1
def union(z):z['union'][0][1][2]+=1
def nocensus(z):z['hold_N4']=True
def cc(z):z['counts']['all'][1]+=1
def receipt(z):z['stages'][0]['rc']=1
P0=json.loads((TOP/'PARENT').read_bytes());TICK=1141562446
def log(f):
    p=TOP/'parent.log';return lambda c:c.write(p,f(p.read_bytes()))
MAIN=b'"'+str(TOP/'code/caller.py').encode()+b'"'
assert (TOP/'parent.log').read_bytes().count(MAIN)==1
def procstat(tick,state='S'):return ('%d (python (x) y) %s '%(P0,state)+' '.join(['1']*18)+' %d 1 1\n'%tick).encode()
# before: seen by the classification that goes into the ticket.   after: happens between ticket and start.
CASES=[
 ('closed present, exit 1',dict(before=lambda c:c.write(TOP/'CLOSED.json',b'{}\n')),refused('UNCLEAR')),
 ('exit 0, no closed',dict(before=lambda c:c.write(TOP/'EXIT',b'0\n')),refused('UNCLEAR')),
 ('exit 0 with closed',dict(before=lambda c:(c.write(TOP/'EXIT',b'0\n'),c.write(TOP/'CLOSED.json',b'{}\n'))),refused('CLOSED')),
 ('hold of another type',dict(before=lambda c:c.edit(TOP/'HOLD',lambda z:z.update(category='RuntimeError'))),refused('UNCLEAR')),
 ('hold of another parent',dict(before=lambda c:c.edit(TOP/'HOLD',lambda z:z.update(parent=5))),refused('UNCLEAR')),
 ('no hold',dict(before=lambda c:c.away(TOP/'HOLD')),refused('UNCLEAR')),
 ('common stop in the run',dict(before=lambda c:c.write(TOP/'COMMON_STOP',b'x')),refused('UNCLEAR')),
 ('common stop in the journal',dict(before=lambda c:c.write(BASE/'journal/COMMON_STOP',b'x')),refused('UNCLEAR')),
 ('hold in the reservation',dict(before=lambda c:c.write(BASE/'reserved/HOLD',b'x')),refused('UNCLEAR')),
 ('parent still alive',dict(before=lambda c:c.write(root/f'proc/{P0}/stat',procstat(TICK))),refused('UNCLEAR')),
 ('parent number reused later',dict(before=lambda c:c.write(root/f'proc/{P0}/stat',procstat(TICK+9))),SEALED),
 ('parent is a zombie',dict(before=lambda c:c.write(root/f'proc/{P0}/stat',procstat(TICK,'Z'))),SEALED),
 ('stack at control line 100',dict(before=log(lambda b:b.replace(b'line 106, in request',b'line 100, in request'))),refused('EARLIER')),
 ('stack at the identity line',dict(before=log(lambda b:b.replace(b'line 117, in assess30',b'line 110, in assess30'))),refused('CARD_OTHER')),
 ('another source line shown',dict(before=log(lambda b:b.replace(b'need(room30(',b'need(roomX0('))),refused('CARD_OTHER')),
 ('text after the stack',dict(before=log(lambda b:b+b'extra\n')),refused('UNCLEAR')),
 ('two stacks',dict(before=log(lambda b:b+b[b.index(b'Traceback'):])),refused('UNCLEAR')),
 ('stage exit 1',dict(before=lambda c:c.edit(TOP/'certificate_original_readback.exit',lambda z:z.update(rc=1))),refused('STAGE')),
 ('stage exit missing',dict(before=lambda c:c.away(TOP/'certificate_original_readback.exit')),refused('STAGE')),
 ('ticket names another classification',dict(ticket=dict(classified='1'*64)),refused('RESOURCE_MARGIN')),
 ('log grew after the ticket',dict(after=lambda c:c.write(TOP/'parent.log',b'more\n'+(TOP/'parent.log').read_bytes())),refused('RESOURCE_MARGIN')),
 ('closed appears after the ticket',dict(after=lambda c:c.write(TOP/'CLOSED.json',b'{}\n')),refused('UNCLEAR')),
 ('one count in one diagnostic',dict(after=lambda c:c.edit(ev(),flip_count)),held('reconcile')),
 ('one maximum in one diagnostic',dict(after=lambda c:c.edit(ev(),union)),held('reconcile')),
 ('one diagnostic missing',dict(after=lambda c:c.away(diag(7))),refused('UNCLEAR')),
 ('one file too many',dict(after=lambda c:c.write(TOP/'audit/diagnostics/9999.json',b'{}\n')),refused('UNCLEAR')),
 ('comparison changed',dict(after=lambda c:c.edit(TOP/'audit/comparison.json',lambda z:z.update(set_changes=z['set_changes']+1))),held('reconcile')),
 ('census on hold',dict(after=lambda c:c.edit(TOP/'audit/census08.json',nocensus)),held('census')),
 ('census count changed',dict(after=lambda c:c.edit(TOP/'audit/census08.json',cc)),held('census')),
 ('formal receipt changed',dict(after=lambda c:c.edit(TOP/'formal.json',receipt)),held('receipts')),
 ('certificate receipt changed',dict(after=lambda c:c.edit(TOP/'certificate.json',lambda z:z.update(counts=[1,2]))),refused('UNCLEAR')),
 ('certificate ledger changed',dict(after=lambda c:c.write(BOX/'cold/certificate/LEDGER.jsonl',(BOX/'cold/certificate/LEDGER.jsonl').read_bytes()+b'\n')),held('receipts')),
 ('done record changed',dict(after=lambda c:c.edit(TOP/'certificate_produce.done',lambda z:z.update(pid=3))),held('receipts')),
 ('readback log changed',dict(after=lambda c:c.write(TOP/'certificate_original_readback.log',b'READBACK_PASS\n')),held('receipts')),
 ('unused program changed',dict(after=lambda c:c.write(TOP/'code/worker.py',b'#\n')),held('original')),
 ('extra file beside the programs',dict(after=lambda c:c.write(TOP/'code/other.py',b'#\n')),held('original')),
 ('release changed',dict(after=lambda c:c.edit(TOP/'release.json',lambda z:z.update(chain='e'*64))),held('original')),
 ('07B supplement changed',dict(after=lambda c:c.edit(S7/'SUPPLEMENT',lambda z:z.update(C_exit=0))),held('original')),
 ('reservation changed',dict(after=lambda c:c.edit(BASE/'reserved/received',lambda z:z['resource'].update(run='x'))),held('original')),
 ('diagnostic rewritten later, same bytes',dict(after=lambda c:c.touch(diag(9))),refused('UNCLEAR')),
 ('receipt rewritten later, same bytes',dict(after=lambda c:c.touch(TOP/'certificate.json')),refused('UNCLEAR')),
 ('ticket for another attempt',dict(ticket=dict(attempt='07B')),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('ticket not PASS',dict(ticket=dict(verdict='HOLD')),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('ruling equals review',dict(ticket=dict(ruling='3'*64,independent_review='3'*64)),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('ticket names another package',dict(ticket=dict(implementation='4'*64)),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('one program byte changed',dict(spoil=lambda f:f.update({'reconcile.py':f['reconcile.py']+b'#'})),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('unlisted program',dict(spoil=lambda f:f.update({'json.py':b'#'})),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('common stop in the job',dict(spoil=lambda f:f.update({'COMMON_STOP':b'x'})),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('a card is visible',dict(env=dict(CUDA_VISIBLE_DEVICES='0')),dict(rc=1,last=['HELD','ValueError'],**NOTHING)),
 ('second start',dict(again=True),SEALED),
 ('main program shown by its relative name',dict(before=log(lambda b:b.replace(MAIN,b'"code/caller.py"'))),SEALED),
 ('main program shown in another folder',dict(before=log(lambda b:b.replace(MAIN,b'"/elsewhere/code/caller.py"'))),refused('CARD_OTHER')),
 ('second program shown by a relative name',dict(before=log(lambda b:b.replace(MAIN.replace(b'caller',b'control'),b'"code/control.py"'))),refused('CARD_OTHER')),
 ('the resource ticket had run out',dict(before=lambda c:c.edit(BASE/'reserved/received',lambda z:z['resource']['schedule'].update(expires_ns=(TOP/'HOLD').stat().st_mtime_ns))),refused('CARD_OTHER')),
 ('the resource ticket still ran',dict(before=lambda c:c.edit(BASE/'reserved/received',lambda z:z['resource']['schedule'].update(expires_ns=(TOP/'HOLD').stat().st_mtime_ns+10**9))),held('original')),
 ('an accepted file has a second name',dict(before=lambda c:(os.link(TOP/'release.json',root/'second'),c.undo.append(lambda:os.remove(root/'second')))),refused('UNCLEAR')),
 ('a window file has a second name',dict(before=lambda c:(os.link(diag(3),root/'second'),c.undo.append(lambda:os.remove(root/'second')))),refused('UNCLEAR')),
 ('certificate receipt names another runtime end',dict(after=lambda c:c.edit(TOP/'certificate.json',lambda z:z.update(runtime_end='e'*64))),held('receipts')),
 ('a needed file is missing before the ticket',dict(before=lambda c:c.away(BOX/'cold/certificate/RUNTIME_END.json')),refused('UNCLEAR')),
]
# Tickets that the sender must refuse on the PC, where a refusal costs nothing.
def without(k):
    def f(z):del z[k]
    return f
PC=[('no '+k,without(k)) for k in sorted(T.KEYS)]+[('another key',lambda z:z.update(note='x')),('another run',lambda z:z.update(run='MT139-CL1311-08-a02')),('another scope',lambda z:z.update(scope='x')),
    ('another start record',lambda z:z['original'].update(START='1'*64)),('another mark',lambda z:z['original'].update(HOLD='1'*64)),('another classification',lambda z:z.update(classified='1'*64)),
    ('not PASS',lambda z:z.update(verdict='HOLD')),('another package',lambda z:z.update(implementation='1'*64)),('another ruling',lambda z:z.update(ruling='1'*64)),('another review',lambda z:z.update(independent_review='1'*64)),('another request',lambda z:z.update(request='1'*64))]
def sender():
    bad=0;s=seen();tk,impl=K.ticket(s);line=b'x\n'+enc(s);give=lambda t,l=line:T.packet(impl,t,sha(t),*K.documents(),l)
    assert give(tk)
    for name,f in PC+[('saved classification of another row',None),('saved classification without its line',None),('two classification lines',None)]:
        z=json.loads(tk);l=line
        if f:f(z)
        elif 'another row' in name:o=dict(s,row='EARLIER');z['classified']=sha(enc(o));l=enc(o)
        elif 'without' in name:l=b'STOP ValueError\n'
        else:l=line+enc(s)
        try:give(enc(z),l);r='sent'
        except (ValueError,KeyError) as e:r=type(e).__name__
        bad+=r=='sent';print('PASS' if r!='sent' else 'FAIL','sender',name,'|',r)
    return bad
if __name__=='__main__':
    before=K.tree(TOP);bad=sender() if part==0 else 0;base=None
    # On Linux every write moves the change time for good, so cases that alter the original come last, one per host.
    names=[n for n in sys.stdin.read().split('\n') if n];assert len(names)==len(set(names))
    table={c[0]:(i,c) for i,c in enumerate(CASES)}
    for i,(name,how,want) in [table[n] for n in names]:
        c=Change()
        try:
            if 'before' in how:how['before'](c)
            s=seen();tk,impl=K.ticket(s,**how.get('ticket',{}))
            if 'after' in how:how['after'](c)
            install(tk,impl,how.get('spoil'))
            env=dict(envv,**how.get('env',{}))
            rc,last,err=start(tk,impl,env);got=result(rc,last);note={}
            z,crc,out,cerr=(lambda r:(json.loads([l for l in r[1].splitlines() if l.startswith('{')][0]) if r[0]==0 else None,)+r)(py(['-',impl,sha(tk)],(T.D/'receive08b.py').read_bytes()))
            state=z and z['state'];expect={0:'SEALED',3:'NOT_APPLICABLE',1:'HELD'}[want['rc']]
            if 'spoil' in how and state is None:state='HELD'   # the collector may stop on the altered job folder as well
            if how.get('again'):
                kept=(K.tree(OUT),(JOB/'receipt').read_bytes());os.rename(JOB/'EXIT',JOB/'EXIT_first')
                rc2,last2,_=start(tk,impl);note=dict(second=[rc2,last2.split(' ')[0]],kept=K.tree(OUT)==kept[0])
                os.remove(JOB/'EXIT');os.rename(JOB/'EXIT_first',JOB/'EXIT')
                rcs,o,e=K.issue(tk,impl,s);note.update(sender=rcs)
                ok2=note==dict(second=[1,'HELD'],kept=True,sender=47)
            else:ok2=True
            ok=got==want and state==expect and ok2
        finally:
            c.back();clear(f'{i:02}_{name}')
        same=K.tree(TOP)==before;bad+=not (ok and same)
        print('PASS' if ok and same else 'FAIL',f'{i:02}',name,'| got',json.dumps(got,sort_keys=True),'| want',json.dumps(want,sort_keys=True),'| row',s['row'],'| collector',state,'| restored',same,json.dumps(note) if note else '',flush=True)
        if not ok:print('   ',err[-600:].replace('\n',' / '))
    print('part',part,'failures',bad)
    sys.exit(bool(bad))
