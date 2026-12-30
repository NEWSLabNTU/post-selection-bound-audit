"""29P only. Synthetic, never reads a station path or calls production or legacy launch."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = os.environ['OMP_NUM_THREADS'] = '1'
import io
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import traceback
import types
from unittest import mock

HERE = Path(__file__).resolve().parent
STORE = HERE / 'records' / 'fiction_p.h5'
COUNT = 2915
KEYS = tuple('%064x' % n for n in range(1, COUNT+1))
ROUTES = tuple('fiction/w%04d' % i for i in range(COUNT,0,-1))
XY, MASK = 'center_gt_trajs', 'center_gt_trajs_mask'
DESIRED = ((XY,0,30,0,2),(MASK,0,30))
SOURCES = [[6444,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py","a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"],
           [6425,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],
           [6426,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],
           [6644,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py","a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094"],
           [6654,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"],
           [7111,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/native_dev_p.py","04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45"]]
CASES = [["member","member scope",0],
         ["pid","holder order",0],
         ["again","member process spent",0],
         ["writable","read-only lease",0],
         ["early","verified stream required",0],
         ["store","store identity",0],
         ["group","group bytes",0],
         ["copy","ordered group source",0],
         ["keypin","ordered group source",0],
         ["unordered","group correspondence",0],
         ["opaque","native group reference required",0],
         ["twice","repeated group",0],
         ["component","group component",0],
         ["fields","native open binding",0],
         ["descriptor","native open binding",0],
         ["reopen","holder order",1],
         ["next","native selection order",0],
         ["soft","local hard link required",0],
         ["external","local hard link required",0],
         ["leaf","local hard link required",0],
         ["kind","native member kind",0],
         ["hard","native object alias",1],
         ["busy","native release required",1],
         ["native_close","native close evidence lost",2915],
         ["raw_close","lease close evidence lost",2915]]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def eq(name, got, want, verbose=True):
    if verbose or got != want:
        print(name,'observed',got,'expected',want,flush=True)
    if got != want:
        raise AssertionError(name)


def files(verbose, do_load=False):
    for _n, rel, pin in SOURCES:
        raw = Path(rel).read_bytes()
        name = Path(rel).stem
        eq(name,sha(raw),pin,verbose)
        if do_load:
            eq('module not shadowed',name in sys.modules,False,False)
            obj = types.ModuleType(name)
            obj.__file__ = str(Path(rel).absolute())
            sys.modules[name] = obj
            exec(compile(raw,obj.__file__,'exec'),obj.__dict__)


def write_fixture():
    # The fictitious names are the reverse of key order and have no source convention.
    disk = io.BytesIO()
    with h5py.File(disk,'w') as f:
        f.create_group('fiction')
        for i, route in enumerate(ROUTES):
            g = f.create_group(route)
            a = np.full((33,4),np.nan,dtype=np.float32)
            a[:30,0] = i
            a[:30,1] = np.arange(30)
            g.create_dataset(XY,data=a)
            g.create_dataset(MASK,data=np.array([1]*30+[0,0,0],dtype=np.uint8))
        f['soft'] = h5py.SoftLink('/'+ROUTES[0])
        f['external'] = h5py.ExternalLink(str(STORE),'/'+ROUTES[0])
        f['alias'] = f[ROUTES[0]]
        leaf = f.create_group('leaf')
        leaf.create_dataset(XY,data=np.ones((30,2)))
        leaf[MASK] = h5py.SoftLink('/'+ROUTES[0]+'/'+MASK)
    raw = disk.getvalue()
    with STORE.open('xb') as out:
        eq('new local fixture bytes',out.write(raw),len(raw))
    return sha(raw)


def one(case, seed, pin):
    files(False, True)
    import native_dev_p as p
    import holder_o as h
    import reader_ready as r
    import origin_ready as o
    from native_s0 import Snapshot
    eq('fields',h.FIELDS,DESIRED,False)
    ev = []
    wire = o.canon(dict(zip(KEYS,ROUTES)))
    digest = lambda s: sha(('fixture-only/'+s).encode('ascii'))
    parts = dict(dev_store=pin,group_map=sha(wire))
    if case=='store':
        parts['dev_store'] = digest('different')
    src = {'shared':{'common':parts}}
    common = dict(parts,scope=o.ORDER,registration=o.PLAN,program=o.ENGINE,
                  runtime=digest('runtime'),columns=digest('columns'),roster=digest('roster'))
    system = dict(projection=digest('proj'+str(seed)),authorization=digest('a'+str(seed)),
                  reservation=digest('r'+str(seed)))
    b = o.canon(dict(seed=seed,arm=o.ARM,windows=COUNT,days=40,profile='BOUND_DEV',
                     common=common,system=system))
    snaps = dict(columns=common['columns'],roster=common['roster'],projection=system['projection'])
    gen = digest('snapshot'+str(seed))
    snap = Snapshot(seed,o.basis(seed,src),gen,{},KEYS,{},snaps)
    proof = dict(generation=gen,keys=digest('other keys') if case=='keypin' else sha(o.canon(KEYS)))
    receipt = dict(seed=seed,binding_sha256=sha(b),generation=gen)
    opened, closes, selections, accepted = [], [], [], []
    original_file = h5py.File
    direct = h5py.Dataset.read_direct

    class Raw(io.FileIO):
        def close(self):
            if not self.closed:
                closes.append('raw')
                super().close()
                if case=='raw_close':
                    raise OSError('lease close evidence lost')

    class Observed(original_file):
        def __init__(self, file, mode=None, **kw):
            eq('native input', (file is port.stream.raw, mode, kw.get('driver'), file.tell()),
               (True,'r','fileobj',0), False)
            ev.append('HDF')
            super().__init__(file,mode=mode,**kw)
        def close(self):
            if self.id.valid:
                closes.append('native')
                super().close()
                if case=='native_close':
                    raise OSError('native close evidence lost')

    def trace(dataset, dest, source_sel=None, dest_sel=None):
        n = len(selections)
        actual = (dataset.name,source_sel,dest.shape,dest_sel)
        target = '/' + ROUTES[n//2] + '/'
        expect = ((target+MASK,slice(0,30),(30,),None) if n%2
                  else (target+XY,(slice(0,30),slice(0,2)),(30,2),None))
        eq('native transfer '+str(n+1),actual,expect,False)
        selections.append(n)
        return direct(dataset,dest,source_sel=source_sel,dest_sel=dest_sel)

    class Original:
        def admit(self,scope,registration_sha256,fields):
            eq('admit arguments',(scope,registration_sha256,fields),(receipt,o.PLAN,DESIRED),False)
            ev.append('admit')
            return dict(split='dev',purpose='scoring',unlocked=True,registration_sha256=o.PLAN)
        def acquire(self):
            ev.append('acquire')
            opened.append(Raw(STORE,'r+' if case=='writable' else 'r'))
            return opened[-1]
        def groups(self):
            ev.append('groups')
            return wire+b'\n' if case=='group' else wire
        def resolve_groups(self,raw,keys):
            eq('original table',(raw is wire, keys==KEYS),(True,True),False)
            ev.append('resolve')
            d = json.loads(raw)
            rows = [(k,d[k]) for k in keys]
            changes = dict(opaque=None,component='../x',soft='soft',external='external',leaf='leaf',
                           kind=ROUTES[0]+'/'+MASK)
            if case in changes:
                rows[0] = keys[0],changes[case]
            if case=='unordered': rows[0] = keys[1],rows[0][1]
            if case=='twice': rows[1] = keys[1],'/'+ROUTES[0]
            if case=='hard': rows[1] = keys[1],'alias'
            return rows

    class Fixture:
        # Trace only. These hooks are not real external evidence or authorities.
        def confirm(self,phase,body,generation):
            if phase!='FETCH': ev.append(phase)
            return generation==gen and body==port.envelope
        def admission(self,scope,gate,fields):
            ev.append('admitted')
            return scope==receipt and fields==DESIRED
        def same_store(self,lease,ident):
            return lease is port.stream.raw and lease.fileno()==opened[0].fileno() and ident==r.identity(opened[0])
        def whole_file(self,lease,ident,n,submitted):
            ev.append('digest')
            return self.same_store(lease,ident) and lease.tell()==0 and n==ident[2] and submitted==pin
        def mapping(self,raw,table,keys):
            ev.append('mapping')
            return raw is wire and keys==KEYS and len(table)==COUNT
        def same_reader(self,session,lease,ident,fields):
            return session.stream is lease and fields==DESIRED and self.same_store(lease,ident)
        def begin(self,n,key,fields):
            return fields==DESIRED and key==KEYS[n-1] and len(selections)==2*(n-1)
        def same_pair(self,session,ref,key,a,m,fields):
            return (session.stream is port.stream.raw and type(a) is type(m) is h5py.Dataset and
                    a.file.id==m.file.id==session._file.id and fields==DESIRED)
        def complete(self,n,key,fields):
            return len(selections)==2*n and key==KEYS[n-1] and fields==DESIRED
        def key(self,n,k):
            accepted.append(k)
            return n==len(accepted) and k==KEYS[n-1]
        def closed(self,session,attempts,full):
            ev.append('native_closed')
            return session.closed and not session._file.id.valid and not opened[0].closed
        def end(self,scope):
            ev.append('end')
            return scope==receipt and opened[0].closed

    def new():
        return p.Development(Original(),seed=20261007 if case=='member' else seed,
                             expected_sha256=sha(b),binding_bytes=b,proof=proof)

    reason = 'ok'
    cur = port = None
    try:
        dev = new()
        if case in ('again','early','pid'):
            if case=='pid': dev._pid=os.getppid()
            dev.admit(receipt,o.PLAN,h.FIELDS)
            if case=='again': new().admit(receipt,o.PLAN,h.FIELDS)
            if case=='early':
                lease = dev.acquire()
                try: dev.groups()
                finally: lease.close()
            raise AssertionError('premature access accepted')
        port = h.Port(snapshot=snap,src=src,expected_sha256=sha(b),binding_bytes=b,
                      authority=Fixture(),dev=dev,proof=Fixture())
        # Earlier phases were independently tested. Stub only their successful handoff.
        port.phase = 'START'
        cur = r.DevelopmentCursor(seed,sha(b),KEYS,parts,port,
                                  lambda phase:port.confirm(phase,port.envelope))
        if case=='copy':
            resolve = dev.resolve_groups
            dev.resolve_groups = lambda c,k: resolve(bytes(bytearray(c)),k)
        if case in ('fields','descriptor'):
            start = dev.open_limited
            def change(f,raw,table,fields):
                if case=='fields': fields=((XY,0,30,0,3),fields[1])
                if case=='descriptor': f=opened[0]
                return start(f,raw,table,fields)
            dev.open_limited = change
        if case=='next':
            resolve_one = p._Session.resolve
            p._Session.resolve = lambda self,ref,k:resolve_one(self,ROUTES[1],k)
        with mock.patch.object(h5py,'File',Observed), mock.patch.object(h5py.Dataset,'read_direct',trace):
            for i,k in enumerate(KEYS):
                key,x,m = cur.fetch(k)
                eq('value '+str(i+1),(key==k,x.shape,m.shape,bool((x[:,0]==i).all()),
                   bool((x[:,1]==np.arange(30)).all()),bool((m==1).all())),
                   (True,(30,2),(30,),True,True,True),False)
                if i==0 and case=='reopen': dev.open_limited(port.stream.raw,wire,port.table,h.FIELDS)
                if i==0 and case=='busy': port.stream.raw.close()
            eq('cursor finish',cur.finish(COUNT),True,False)
    except (o.Stop,OSError) as err:
        reason = str(err)
        if cur is not None and not cur.closed:
            cur.abort()
    n = COUNT if case=='ok' else next(n for k,_,n in CASES if k==case)
    expected = 'ok' if case=='ok' else next(msg for k,msg,_ in CASES if k==case)
    eq(str(seed)+' '+case,reason,expected)
    eq('native selections / accepted windows / success', (len(selections),len(accepted),'end' in ev),
       (n*2,n,case=='ok'))
    eq('stream ownership', (len(opened),sum(x.closed for x in opened),closes.count('raw'),
       closes.count('native')), (int('acquire' in ev),)*3+(int('HDF' in ev),))
    eq('ordered close',closes,(['native'] if 'HDF' in ev else [])+(['raw'] if opened else []),False)
    if case=='ok':
        eq('single member sequence',ev,['RESERVED_BEFORE_DEV','admit','admitted','acquire','digest',
           'groups','resolve','mapping','OPEN_ONCE','HDF','native_closed','CLOSED','end'])
        eq('identity passes, ordered keys, close', (cur.opens,cur.hashes,port.stream.starts,
           tuple(accepted)==KEYS,port.proved,cur.finished), (1,1,1,True,True,True))
    print('member completed',case,seed,os.getpid(),flush=True)


def run():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan',sha((HERE/'PLAN_P.tsv').read_bytes()),sys.argv[2])
    files(True)
    print('PC-only',sys.version, 'h5py',h5py.__version__,'HDF5',h5py.version.hdf5_version,'numpy',np.__version__)
    pin=write_fixture()
    print('only synthetic HDF5',pin)
    seen=[]
    cases=[('ok',k) for k in (20261006,20261007,20261008)] + [(k,20261006) for k,_,_ in CASES]
    for case,seed in cases:
        out=subprocess.run([sys.executable,'-IB','-X','utf8',str(Path(__file__).resolve()),'fixture',
                            case,str(seed),pin],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        raw=out.stdout.decode('utf-8',errors='replace')
        print(raw, end='',flush=True)
        eq(case+' child exit',out.returncode,0)
        last=raw.strip().splitlines()[-1].split()
        eq('child signature',last[:4],['member','completed',case,str(seed)],False)
        if case=='ok': seen.append(last[-1])
    eq('new positive pids',len(set(seen)),3)
    eq('fixture unchanged',sha(STORE.read_bytes()),pin)
    files(True)
    eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    eq('plan after',sha((HERE/'PLAN_P.tsv').read_bytes()),sys.argv[2])
    print('PASS 3 synthetic members',COUNT*3,'ordered reads',len(KEYS),'unique synthetic keys',
          len(CASES),'intentional refusals')


if __name__=='__main__':
    try:
        import numpy as np
        import h5py
        if len(sys.argv)==5 and sys.argv[1]=='fixture':
            one(sys.argv[2],int(sys.argv[3]),sys.argv[4])
        else:
            run()
    except BaseException:
        traceback.print_exc(file=sys.stdout)
        sys.exit(1)
