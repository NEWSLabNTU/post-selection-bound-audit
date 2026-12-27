"""Forked synthetic projection writer exits before new adapter restores, no writer memory inheritance."""
from crashcheck_r2 import *
bundle=HERE.parents[1]/'cl1329_hp_combo'/'a05_synth'/'inputs05.zip'
assert sha(bundle.read_bytes())=='c94aa37eecf80e02185e573dbd6ae0bdd8b5f19ec899daac3c867f6e0260b9cb'
sys.path.insert(0,str(bundle))
import combo05 as c
def input_only(s):
    ws,a=c.make_inputs(SEEDS[0]) # one common synthetic cache across seeds
    for row,win in zip(c.ROSTER,ws):
        assert row[0]==win.key
        win.system=s;win.rec=row[1];win.day=row[2]
        win.single=F({k:np.frombuffer(v.tobytes(),v.dtype).reshape(v.shape) for k,v in win.single.items()})
        win.kind=win.single['a_type']
        for k in ('tensor_sha256','post_ids_sha256'):
            win.side[k]=DigestList(win.side[k],len(win.kind))
        win.side=F(win.side);win.hist=F(win.hist)
    plans=c.preflight(s,ws,a)
    checks=F({win.key:sha(c.transport.encode(p[3])) for win,p in zip(ws,plans)})
    return N(windows=ws,pin=N(seed=s,grant=link),header=F({'mock':s}),grant=link,
             authorised_roster=c.ROSTER,coefficients=F(a),f0_columns=tuple(range(36)),
             bound_f0_columns=tuple(range(36)),companions=F({r.key:tuple(sorted(p[1])) for r,p in zip(ws,plans)})),checks
def build_only(path):
    fd=os.open(path,os.O_DIRECTORY)
    st=Stage(fd,codec,link)
    for s in SEEDS:
        pack,checks=input_only(s)
        if s==SEEDS[0]:
            st.shared((b'synthetic',tuple(c.ROSTER),tuple(r+('sim',) for r in c.ROSTER)),pack.windows)
        st.seed(s,pack,checks)
    return st.confirm(hist,cpu)
def main():
    with tempfile.TemporaryDirectory() as path:
        a,b=os.pipe()
        pid=os.fork()
        if not pid:
            os.close(a)
            try:
                sig=build_only(path)
                assert os.write(b,sig.encode())==64
            except BaseException:
                import traceback
                traceback.print_exc()
                os._exit(1)
            os._exit(0)
        os.close(b);sig=os.read(a,65).decode();os.close(a)
        assert os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])==0
        print('writer exited before restore, verified synthetic projection size',sum(p.stat().st_size for p in Path(path).iterdir()))
        def only(*x):
            assert x==(sig,link,hist,cpu) and not getattr(only,'used',False)
            only.used=True
            return True
        fd=os.open(path,os.O_DIRECTORY)
        st=Restore(fd,codec,sig,link,hist,cpu,only)
        st.shared(lambda x,y,z: [r[:3] for r in z])
        for s in SEEDS:
            p,q=st.seed(s,N(seed=s,grant=link),c.transport.encode)
            plans=c.preflight(s,p.windows,p.coefficients)
            assert all(sha(c.transport.encode(v[3]))==q[r.key] for r,v in zip(p.windows,plans))
            print('synthetic',s,'strict preflight after restore + historical bytes PASS',len(plans),sum(len(r.kind) for r in p.windows))
        os.close(fd)
if __name__=='__main__':main()
