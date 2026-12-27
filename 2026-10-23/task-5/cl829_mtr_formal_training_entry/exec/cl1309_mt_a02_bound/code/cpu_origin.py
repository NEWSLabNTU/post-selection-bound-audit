"""MT-CL1308-a02, private 241 CPU process. No model and no general-purpose input API."""
import contextlib, hashlib, json, os, re, stat, sys
from pathlib import Path
from types import SimpleNamespace

PKG=Path(__file__).resolve().parent
OUT=Path('/out')
RUN='MT-CL1308-a02'
BASE=Path('/home/thsxw/mtr_formal_241')
CONFIG={20261006:'evo_nas_cuda_recovery16',20261007:'evo_nas_s07_a0008',20261008:'evo_nas_s08_a0004'}

def need(ok):
    if not ok: raise ValueError('origin check failed')

def sha(b):return hashlib.sha256(b).hexdigest()
def pack(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def syncdir(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def create(p,b):
    with p.open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    syncdir(p.parent)
    return sha(b)

def spec(pins,rows,ids):
    cfg={p['run_identity']:BASE/CONFIG[int(p['seed'])]/('MTR_WOMD_S'+p['seed']+'_NAS.json') for p in pins}
    h={BASE/'membership_v1/membership.jsonl':pins[0]['membership']}
    for p in pins:
        h[BASE/'membership_v1'/('order_'+p['seed']+'.jsonl')]=p['order']
        h[cfg[p['run_identity']]]=p['run_config_sha256']
    for r in rows:
        path=Path(r['train_mtr_241'])
        h[path]=r['artifact']
        h[path.parent/'file_list.pkl']=r['file_list_sha']
        h[path.parent.parent/'complete.json']=r['complete_sha']
    for r in ids:h[Path(r['identity_candidate_241'])]=r['expected_identity_sha256']
    need(len(h)==407)
    return cfg,h

def stable(fd):
    st=os.fstat(fd)
    need(stat.S_ISREG(st.st_mode) and st.st_size>0)
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns

class Origin:
    def __init__(self,pins,rows,ids):
        self.cfg,self.allow=spec(pins,rows,ids)
        self.used=set()
        self.inodes=set()
        self.verified=set()
        self.raw={r['root_id']:Path(r['identity_candidate_241']) for r in ids}
    def claim(self,p,d):
        need(p in self.allow and self.allow[p]==d and p not in self.used)
        need(p.is_absolute() and p.resolve(strict=True)==p)
        self.used.add(p)
    def before(self,fd,p):
        state=stable(fd)
        need(state==self.mounted[p][:5])
        need(state[:2] not in self.inodes)
        self.inodes.add(state[:2])
        return state
    @contextlib.contextmanager
    def single(self,p,d):
        self.claim(p,d)
        with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
            state=self.before(f.fileno(),p)
            yield f
            need(stable(f.fileno())==state and f.tell()==state[2])
        self.verified.add(p)
    def bound_bytes(self,path,d):
        with self.single(Path(path),d) as f:
            data=f.read()
            need(sha(data)==d)
            return data
    def configuration(self,name,d):
        return self.bound_bytes(self.cfg[name],d)
    def consume_once(self,rid,path,d):
        need(Path(path)==self.raw[rid])
        return self.single(Path(path),d)
    def snapshot_receipt(self,rid):
        # This is a proposed binding. Verification is completed on the open HDF5 descriptor.
        r=self.rows[rid]
        path=Path(r['train_mtr_241'])
        cert=json.loads(self.bound_bytes(path.parent.parent/'complete.json',r['complete_sha']))
        files=cert['pack']['files']
        need(cert['label']==rid[-5:] and cert['pack']['records']==cert['build']['mtr_count'])
        need(files['0.h5']['sha256']==r['artifact'] and files['file_list.pkl']['sha256']==r['file_list_sha'])
        fl=self.bound_bytes(path.parent/'file_list.pkl',r['file_list_sha'])
        need(len(fl)==files['file_list.pkl']['bytes'])
        return SimpleNamespace(path=str(path),artifact=r['artifact'],complete=r['complete_sha'],
                  file_list=r['file_list_sha'],size=files['0.h5']['bytes'],records=cert['pack']['records'])
    @contextlib.contextmanager
    def identity_snapshot(self,r,proof):
        import h5py
        p=Path(proof.path)
        self.claim(p,proof.artifact)
        with h5py.File(p,'r',driver='sec2') as src:
            fd=src.id.get_vfd_handle()
            before=self.before(fd,p)
            need(before[2]==proof.size)
            digest=hashlib.sha256()
            offset=0
            while offset<before[2]:
                data=os.pread(fd,min(8388608,before[2]-offset),offset)
                need(data)
                digest.update(data)
                offset+=len(data)
            need(digest.hexdigest()==proof.artifact and stable(fd)==before and len(src)==proof.records)
            yield src
            need(stable(fd)==before)
        self.verified.add(p)
    def commit_private_once(self,sdc,roster,pins,rows):
        need(self.verified==self.used==set(self.allow))
        # The parent publishes a closure only after observing the real successful exit.
        projection=create(OUT/'identity.private',pack(sdc))
        keys=create(OUT/'roster.private',pack(roster))
        return create(OUT/'candidate.json',pack(dict(run=RUN,inputs=len(self.used),roots=len(rows),
            converted=sum(map(len,sdc.values())),members=486484,excluded=507,ego=len(roster),
            projection=projection,roster=keys,package=sys.argv[1])))

def worker():
    need(PKG==Path('/pkg') and sys.flags.isolated and sys.dont_write_bytecode)
    need(len(sys.argv)==3 and re.fullmatch('[a-f0-9]{64}',sys.argv[2]))
    probe=sys.argv[1]=='probe'
    package=sys.argv[2] if probe else sys.argv[1]
    need(os.getenv('CUDA_VISIBLE_DEVICES')=='' and os.nice(0)==19)
    need(sha((PKG/'PACKAGE.tsv').read_bytes())==package)
    import csv, subprocess
    need(subprocess.check_output(['/usr/bin/ionice','-p',str(os.getpid())]).strip()==b'idle')
    for row in csv.DictReader((PKG/'PACKAGE.tsv').read_text().splitlines(),delimiter='\t'):
        need(sha((PKG/row['file']).read_bytes())==row['sha256'])
    sys.path.insert(0,str(PKG))
    import origin241
    payload=[(PKG/n).read_bytes() for n in ('BINDINGS.tsv','ROOTS.tsv','IDENTITY241.tsv')]
    pins,rows,ids=origin241.tables(*payload)
    obj=Origin(pins,rows,ids)
    obj.rows={r['root_id']:r for r in rows}
    if probe:
        need(not OUT.exists() and not Path('/start.json').exists())
        return
    need(not list(OUT.iterdir()))
    grant=Path('/start.json').read_bytes()
    need(sha(grant)==sys.argv[2])
    rec=json.loads(grant)
    need(rec['run']==RUN and rec['role']=='origin' and rec['package']==package)
    need(rec['scope']==sha(pack({str(p):d for p,d in obj.allow.items()})))
    from metadata_only import inspect, fingerprint, PHYSICAL
    need(rec["physical"]==PHYSICAL)
    mounted,counts=inspect(obj.allow,mounted=True)
    obj.mounted=mounted
    need(counts=={'ok':407} and fingerprint(mounted)==rec['metadata'])
    os.write(1,b'BOUND\n')
    origin241.reconcile(obj,*payload)

if __name__=='__main__':
    os.umask(0o077)
    try:
        if sys.argv[1]!='probe':os.write(1,b'ENTERED\n')
        worker()
    except BaseException:sys.exit(71)
