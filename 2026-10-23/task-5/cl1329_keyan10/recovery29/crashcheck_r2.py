"""Synthetic-only Linux crash recovery and tamper tests. No server/data entry point."""
import io, os, sys, hashlib, tempfile, zipfile
from pathlib import Path
from types import MappingProxyType as F, SimpleNamespace as N
import numpy as np
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from vault import Stage,Restore,SEEDS,Codec,sha,wire
raw=(HERE.parent/'a04'/'hp29'/'bound24_r2.zip').read_bytes()
assert sha(raw)=='0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z=zipfile.ZipFile(io.BytesIO(raw))
w=zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip')))
def code(name):
    k,=[n for n in w.namelist() if n.endswith('/'+name)]
    return w.read(k)
exec(compile(code('identity.py'),'identity.py','exec'))
codec=Codec(DigestList)
link=sha(b'synthetic-only')
hist=sha(b'counter closed')
cpu=sha(b'cpu.closed')
def checked(fn):
    try:fn()
    except (ValueError,FileNotFoundError,FileExistsError,TypeError):return
    raise AssertionError('negative accepted')
def stamp(a):return sha(codec.encode(a))
def setup():
    a=np.arange(24,dtype='<f4').reshape(2,3,4)
    a[0,0,0]=-0.;a[0,0,1]=np.nan
    common=tuple(N(key=f'synth-{j}',rec='test',day='d',L=j,cache_hash=link,
           cache=F({'w':a,'empty':np.empty((0,21,39),'f4')}),meta=F({'x':(1,None,True)}),
           ctx18=np.arange(18,dtype='<f8') if j else None,speed=0.25) for j in range(2))
    roster=tuple((w.key,w.rec,w.day) for w in common)
    triple=b'synthetic only',roster,tuple(r+('city',) for r in roster)
    return triple,common
def seedpack(t,c,s):
    rows=[]
    for w0 in c:
        n=(1 if not w0.L else 143)
        rng=np.random.default_rng(s+n)
        single=F(dict(a_type=np.ones(n,'i1'),top1=np.zeros(n,'i2'),traj=rng.normal(size=(n,6,60,5)).astype('<f4'),probs=rng.random((n,6)).astype('<f4')))
        dest=F({'N6':rng.normal(size=(30,2)),2:np.ones((30,2))})
        rows.append(N(**vars(w0),side=F(dict(tensor_sha256=DigestList([link]*n,n),n_actions=n)),single=single,kind=single['a_type'],system=s,
             hist=F(dict(final=dest,acted_1=np.bool_(1),s_rows=(np.int64(0),)))))
    checks=F({w.key:stamp(w.hist['final']) for w in rows})
    pack=N(windows=tuple(rows),authorised_roster=list(t[1]),pin=N(seed=s,grant=link),grant=link,
        coefficients=F({'s.beta':np.ones((36,60))}),f0_columns=('a',),bound_f0_columns=('a',),
        header=F({'model':s}),companions=F({r.key:((1,2),) for r in rows}),anchor_speed=F({r.key:r.speed for r in rows}))
    return pack,checks
def build(path,die):
    fd=os.open(path,os.O_DIRECTORY)
    st=Stage(fd,codec,link)
    triple,common=setup()
    st.shared(triple,common)
    for s in SEEDS:st.seed(s,*seedpack(triple,common,s))
    if die:os._exit(77)
    h=st.confirm(hist,cpu)
    checked(lambda:st.confirm(hist,cpu))
    return h
def crash(path,early):
    read,write=os.pipe()
    pid=os.fork()
    if not pid:
        os.close(read)
        try:
            h=build(path,early)
            assert os.write(write,h.encode())==64
            os._exit(78)
        except BaseException:
            import traceback
            traceback.print_exc()
            os._exit(99)
    os.close(write)
    h=os.read(read,65).decode()
    os.close(read)
    assert os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])==(77 if early else 78)
    return h
def main():
    assert __debug__
    print('python',sys.version.split()[0],'numpy',np.__version__,flush=True)
    with tempfile.TemporaryDirectory() as path:
        assert not crash(path,True)
        fd=os.open(path,os.O_DIRECTORY)
        assert not (Path(path)/'committed').exists()
        checked(lambda:Restore(fd,codec,link,link,hist,cpu,lambda *x:True))
        checked(lambda:Stage(fd,codec,link))
        os.close(fd)
    with tempfile.TemporaryDirectory() as path, tempfile.TemporaryDirectory() as reg:
        h=crash(path,False)
        fd=os.open(path,os.O_DIRECTORY)
        def auth(*args):
            assert args==(h,link,hist,cpu)
            with (Path(reg)/'spent').open('xb') as f:
                f.write(wire(args));f.flush();os.fsync(f.fileno())
            return True
        def open_test(**kw):return Restore(fd,codec,kw.get('h',h),kw.get('link',link),hist,kw.get('cpu',cpu),kw.get('claim',lambda *x:True))
        checked(lambda:open_test(h=link))
        checked(lambda:open_test(link=h))
        checked(lambda:open_test(cpu=h))
        checked(lambda:open_test(claim=lambda *x:False))
        a=open_test(claim=auth)
        checked(lambda:open_test(claim=auth))
        t,c=setup()
        assert a.shared(lambda x,y,z:y)==t
        checked(lambda:a.shared(lambda x,y,z:y))
        checked(lambda:a.seed(SEEDS[1],None,None))
        for s in SEEDS:
            p,q=seedpack(t,c,s)
            pp,qq=a.seed(s,p.pin,codec.encode)
            assert q==qq and set(vars(pp))==set(vars(p))
            for field in vars(p):
                if field not in ('pin','windows'):assert stamp(vars(pp)[field])==stamp(vars(p)[field])
            for old,new in zip(p.windows,pp.windows):
                assert set(vars(old))==set(vars(new))
                for name in vars(old):assert stamp(vars(old)[name])==stamp(vars(new)[name]),name
                assert new.kind is new.single['a_type'] and new.side['tensor_sha256'][0]==link
                checked(lambda:new.single['traj'].setflags(write=True))
        assert a.pos==4
        print('crash before commit refused, postcommit independent restore 3/3, byte identical, readonly, single-use, wrong pins/seed denied')
        # Modify only an ephemeral synthetic test artifact.
        f=Path(path)/'shared'
        f.chmod(0o600)
        with f.open('r+b') as fp:
            fp.seek(-1,os.SEEK_END);fp.write(b'X')
        f.chmod(0o400)
        checked(lambda:open_test().shared(lambda x,y,z:y))
        checked(lambda:codec.encode(np.asarray([object()],dtype=object)))
        os.close(fd)
        print('tamper and object-dtype refused. SYNTHETIC ONLY PASS')
if __name__=='__main__':main()
