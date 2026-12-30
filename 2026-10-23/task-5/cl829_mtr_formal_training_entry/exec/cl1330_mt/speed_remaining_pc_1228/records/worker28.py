"""Foreground PC fixture worker. Only hashed local names below this script's fresh synthetic directory."""
import sys,json,tracemalloc,time
from pathlib import Path
rec=Path(__file__).resolve().parent
sys.path.insert(0,str(rec.parent))
from custody28 import Holder,run,j,CODE,wire,parse,H,demand
from peer28 import deposit

case=sys.argv[1]
demand(case in ('missing','moved','wrong','whole','revoked'),'lab-case')
tracemalloc.start()
def ask(what,*args):
    sys.stdout.buffer.write(wire([what,*args])+b'\n')
    sys.stdout.buffer.flush()
    return parse(sys.stdin.buffer.readline())

class Lab:
    lab_only=True
    def __init__(self):
        self.log=[]
        self.admin=[]
    def take(self,ticket,key,path,h):
        self.consume(ticket,key,path,h)
        (self.admin if key[0]=='admin' else self.log).append([key,path,h])
        return (rec/'lab_files'/H(path.encode())).read_bytes()
    def status(self,t):
        return self.stat
    def claim(self,scope,code):
        lease,self.stat=ask('lease',scope,code)
        demand(lease['lab_only'] is True,'pc')
        return lease
    def open_role(self,t,r,acks):
        return ask('identity',t,r,acks)
    def primary(self,t,acks):
        return ask('main',t,acks)
    def verify(self,t,k,z,summary):
        return tuple(ask('review',t,k,z,summary.decode()))

def execute():
    proof,direct_calls=[],[]
    lab=Lab()
    h=Holder(lab,lab,lab)
    if case in ('missing','moved','revoked'):
        try:
            h.acquire(j.SCOPE,CODE)
            h.admin(h.ticket,'planted')
            status='not-stopped'
        except ValueError as e:
            status=str(e)
        summary=b''
    else:
        # Passive single-worker observation. No injected numerical function or extra fetch.
        def watch(frame,event,arg):
            if event!='call':return
            name=frame.f_code.co_name
            if name not in ('decode','donor','paired_point'):return
            if Path(frame.f_code.co_filename).name!='post27.py':return
            if name=='decode':
                f=frame.f_locals
                proof.append([f['name'],list(f['subset'])])
            else:
                direct_calls.append(name)
        sys.setprofile(watch)
        try:x=run(h)
        finally:sys.setprofile(None)
        status=x['status'] if x['status']=='aggregate' else x
        summary=x.get('summary',b'')
    peak=tracemalloc.get_traced_memory()[1]
    deposit(rec/(case+'_worker.json'),wire(dict(status=status,peak=peak,
            admin=lab.admin,items=lab.log,accepted=h.confirmations,columns=proof,direct=direct_calls)))
    sys.stdout.buffer.write(wire(['end',summary.decode()])+b'\n')
    sys.stdout.buffer.flush()
    return 0 if status=='aggregate' else 9

if __name__=='__main__':
    raise SystemExit(execute())
