"""Original 118 operator only, after explicit site release and code verification.
Derive in-domain parameters from reviewed private evidence. No weights, target, forward, write or issue.
The caller retains the private output inside the domain. Only external review binds a ticket hash.
"""
import os,sys,json,socket,hashlib,re
from pathlib import Path
def ok(q):
    if not q:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def identity(p):
    ok(p.resolve(strict=True)==p and p.is_file())
    s=p.stat()
    return [s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns]
def read(p,h):
    identity(p);b=p.read_bytes();ok(sha(b)==h);return b
def derive(domain,evidence,pin):
    ok(socket.gethostname()=='newslab-118-server' and domain in ('B1','B2'))
    ok(sys.flags.isolated and sys.dont_write_bytecode and os.environ['CUDA_VISIBLE_DEVICES']=='')
    v=Path('/mnt/renegade/thsxw');home=Path('/home/thsxw')
    a=home/'dense_B1_cl1306';b=v/'dense_B1_cl1306';c=v/'cl1148_ctrain/dense_B2_cl1306_a02'
    roots=[a,b] if domain=='B1' else [c]
    package=roots[0]/'package'
    src=Path(evidence)
    ok(src.parent==(home if domain=='B1' else c.parent) and src.name==pin+'.json' and re.fullmatch('[a-f0-9]{64}',pin))
    t=json.loads(read(src,pin))
    ok(t['id']=='DT-'+domain+('-CL1307-a02' if domain=='B2' else '-CL1307-a01') and t['released'] is True)
    ok(t['manifest']=={'B1':'0ff830ded961471952a148495457f842ded9479114652290241253afd2f2df03',
                      'B2':'3f711cce5d42799ef3b476b409df953bbf663973d644af6613a0436c4ab664b0'}[domain])
    for name,h in json.loads(read(package/('MANIFEST.'+domain),t['manifest'])).items():read(package/name,h)
    for k in ('review','quota_evidence','no_prior','registry','admission','python','torch_C','joblog'):
        ok(re.fullmatch('[0-9a-f]{64}',t[k]) and len(set(t[k]))>1)
    sys.path.insert(0,str(package))
    from cl1306_keyan10.dense import b12 as m,stream
    import site118 as site
    ok(sys.executable==site.PY)
    t.update(owner='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5',
             request='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec',
             claims='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0',
             evidence=pin)
    ok(len(t['quota'])==len(roots) and all(type(q)==int and q>0 for q in t['quota']))
    for p in roots:ok(p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.stat().st_mode&0o777==0o700)
    t['roots']=[[p.stat().st_dev,p.stat().st_ino] for p in roots]
    fs=[os.statvfs(p) for p in roots]
    t['block']=[f.f_frsize for f in fs]
    t['available']=[f.f_frsize*f.f_bavail for f in fs]
    t['inode_floor']=[int(n) for n in t['inode_floor']]
    ok(len(t['inode_floor'])==len(fs) and min(t['inode_floor'])>0)
    if domain=='B1':
        # One explicitly reviewed wave, no second attempt after issue. All inputs here are the signed action index.
        wave=tuple(t['wave'])
        ok(wave in (m.SEEDS,m.SEEDS[:2],m.SEEDS[2:]))
        if wave==m.SEEDS[2:]:read(a/'first/complete',t['previous'])
        data=read(site.NATIVE/'windows.jsonl',m.WINDOWS)
        ok(type(t['training_done']) is bool)
        leave=[30_000_000_000,15_000_000_000]
        future=[0,0 if t['training_done'] else 896234890]
        scratch=t['scratch'];index=t['index']
        ok(len(scratch)==len(index)==2 and all(x+y>=512000000 for x,y in zip(scratch,index)))
        t['floor']=[x+y for x,y in zip(leave,future)]
        inodes=[f.f_favail-n for f,n in zip(fs,t['inode_floor'])]
        items,used,assignment=stream.plan(data,t['available'],t['quota'],t['block'],inodes,leave,scratch,index,future,wave)
        t['budgets']=[dict(free=min(t['available'][i],t['quota'][i]),granule=t['block'][i],leave=leave[i],
                           training=future[i],scratch=scratch[i],manifests=index[i]) for i in (0,1)]
        t.update(used=used,assignment=assignment)
    else:
        ok(tuple(t['wave'])==m.SEEDS)
        t['floor']=[15_000_000_000]
        ok(min(t['available'][0],t['quota'][0])>=20_000_000_000)
        training=t['training']
        ok(len(training)==100 and list(training)==sorted(training))
        for r,info in training.items():
            ok(re.fullmatch('training-[0-9]{5}',r))
            p=c.parent/'full_v1/common'/(r+'.npz')
            receipt=json.loads(read(p.with_suffix('.receipt.json'),info['receipt']))
            ok(receipt['root']==r and receipt['limit'] is None and receipt['sha256']==info['common'])
            ok(identity(p)==info['common_stat'] and identity(site.PACKS/(r+'.sqlite'))==info['pack'])
    return t
if __name__=='__main__':
    result=derive(*sys.argv[1:])
    sys.stdout.buffer.write(json.dumps(result,sort_keys=True,allow_nan=False,separators=(',',':')).encode())
