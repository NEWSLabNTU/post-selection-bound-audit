"""Linux receipt, three child processes, original socket framing. Synthetic tensor double only."""
import os,sys,socket,contextlib,tempfile,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).with_name('combo05.zip')))
import combo05 as c
import numpy as np
class Tensor:
    device='cpu'
    def __init__(self,x):self.x=x;self.dtype=x.dtype;self.shape=x.shape
    def stride(self):return tuple(k//self.x.itemsize for k in self.x.strides)
    def detach(self):return self
    cpu=float=detach
    def numpy(self):return self.x
class StandIn:
    training=False
    calls=items=0
    torch=c.NS(no_grad=contextlib.nullcontext)
    @property
    def model(self):return self
    def to_tensors(self,*x):return x
    def assemble(self,x,mask,roads,roadmask,index):
        agents=np.concatenate([x[...,:2],mask[...,None]],axis=-1)
        return dict(ego_in=Tensor(agents[:,0]),agents_in=Tensor(agents.transpose(0,2,1,3)),
                    roads=Tensor(np.concatenate([roads[...,:2],roadmask[...,None]],axis=-1)))
    def _forward(self,feed):
        ids=feed['agents_in'].x[:,0,:,0]
        n=len(ids)
        y=np.zeros((n,6,60,5),'f4')
        y[:,:,:,0]=(-(ids>=20).sum(axis=1)-.5*(ids==28).any(axis=1))[:,None,None]
        p=np.zeros((n,6),'f4');p[:,0]=1
        return dict(predicted_trajectory=Tensor(y),predicted_probability=Tensor(p))
def trial():
    parents={};checks={};paths={};children={}
    with tempfile.TemporaryDirectory() as tmp:
        fd=os.open(tmp,os.O_DIRECTORY)
        for s in c.SEEDS:
            ws,a,plans=c.prepare(s)
            checks[s]={k:c.digest(c.transport.encode(p[3])) for (k,_,_),p in zip(c.ROSTER,plans)}
            parent,child=socket.socketpair()
            pid=os.fork()
            if pid==0:
                parent.close()
                for _,link in parents.values():link.close()
                try:
                    ws,a=c.make_inputs(s)
                    plans=c.preflight(s,ws,a)
                    child.sendall(bytes.fromhex(c.digest(b''.join(c.transport.encode(p[3]) for p in plans))))
                    assert child.recv(1)==b'Y'
                    dest=c.receipt.Restricted(fd,s,c.GRANT,ws,{w.key:p[1] for w,p in zip(ws,plans)})
                    sink=c.observe.Stream(c.reducer.Reducer(s,c.ROSTER,dest))
                    ad=StandIn()
                    n=c.policy.execute(c.m,ad,s,ws,a,plans,sink,c.ACT.ridge)
                    assert sink.count==[156,3,156,3] and n==3 and ad.items==321
                    sink.r.finish(sink.count)
                    digest=c.transport.send(child,s,c.ROSTER,c.GRANT,sink.paths)
                    child.close()
                    c.receipt.put(fd,str(s)+'.synthetic_terminal',c.receipt.wire([digest,dest.receipt]))
                except BaseException:
                    import traceback
                    traceback.print_exc()
                    os._exit(1)
                os._exit(0)
            child.close();parent.settimeout(45)
            parents[s]=pid,parent
            assert c.transport.exact(parent,32)==hashlib.sha256(b''.join(c.transport.encode(p[3]) for p in plans)).digest()
        for s,(pid,link) in parents.items():
            link.sendall(b'Y')
            with link:received,terminal=c.transport.receive(link,s,c.ROSTER,c.GRANT,checks[s])
            rc=os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])
            assert rc==0
            base=Path(tmp)/str(s)
            raw=base.with_suffix('.summary').read_bytes()
            summary=json.loads(raw)
            assert summary['index_sha256']==c.digest(base.with_suffix('.idx').read_bytes())
            assert json.loads(base.with_suffix('.synthetic_terminal').read_bytes())==[terminal,c.digest(raw)]
            children[s]=dict(exit=rc,terminal=terminal)
            paths.update(received)
        reports=c.observe.aggregate(paths,c.ROSTER,list(c.ROSTER))
        assert [0 if v is None else len(v) for v in reports.values()]==[24,0,24,24,24,0]
        pin=c.receipt.combined(fd,c.GRANT,reports,children)
        assert c.digest((Path(tmp)/'closed.json').read_bytes())==pin
        os.close(fd)
        print('POSIX synthetic 3-child barrier, 3x159 index rows, 3x3 U-only keys, H digest, socket EOF, exit 0x3, summaries, aggregate and close PASS')
if __name__=='__main__':trial()
