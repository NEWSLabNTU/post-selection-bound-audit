# Source archive is built from PC-only administrative code. No server package or order is imported.
import sys,os,json,time,hashlib,base64,zlib,tempfile,subprocess,stat,datetime,socket,sqlite3,traceback,signal
from pathlib import Path
from types import SimpleNamespace as NS
from dataclasses import asdict
H=lambda b:hashlib.sha256(b).hexdigest()
C=lambda d:json.dumps(d,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
SRC=json.loads(zlib.decompress(base64.b64decode('__CONTENTS__')))
env=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
py=env/'bin/python'
assert sys.flags.no_site and sys.flags.isolated and sys.dont_write_bytecode
assert socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090
assert H(py.read_bytes())=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
def write(p,b,mode=0o600):
    assert tmp in p.parents and not p.exists()
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(b.encode() if isinstance(b,str) else b)
    p.chmod(mode)
def display_error(t,v,tb):
    print('synthetic fault',t.__name__,[(Path(x.filename).name,x.lineno,x.name) for x in traceback.extract_tb(tb)],flush=True)
sys.excepthook=display_error
def run():
    W=tmp/'home/heldout'
    S=W/'q6_cl1330_a01'
    AC=S/'ac2'
    O=S/'outer'
    V=S/'reader_resume30'
    pc=tmp/'fixture_counter'
    old=str(S/'reader_env/lib/python3.10/site-packages/custody30/peer.json')
    def relocate(s):
        return s.replace('/home/thsxw/cl131/cl1005_multiobj/heldout',str(W)).replace('/home/thsxw/cl999_ho7b_decision/cache',str(tmp/'cache')).replace("HOME='/home/thsxw'","HOME="+repr(str(tmp)))
    for k in ('/home/thsxw/cl131/cl1005_multiobj/heldout',):
        assert k not in str(W)
    for n,b in SRC['ac'].items():write(AC/n,relocate(b))
    files={p.name:H(p.read_bytes()) for p in AC.iterdir()}
    manifest=''.join(h+'\t'+n+'\n' for n,h in sorted(files.items())).encode()
    assert len(files)==27
    write(S/'ac2.tsv',manifest)
    original=b'{"fixture":true}'
    write(W/'cfg/label_real.json',original)
    tm='2026-01-01 01:01:01 +0800'
    sys.path[:0]=[str(AC)]
    import ho_reader,site_entry as se,q6
    d=H(b'fiction')
    before=(ho_reader.AccessLog.HEAD+f'\n- 第 1 条前半 | PC 时刻 {tm} | 241 时刻 {tm} | 放行单 {d} | 读取器 {d} | 封存清单 {d} | 目的 {ho_reader.PURPOSE_FIRST}\n- 第 1 条后半 | 读取窗数 100000 | 退出码 0 | 241 时刻 {tm}\n').encode()
    assert len(before)==497
    request=('fixture '+H(manifest)).encode()
    owner=('fixture '+H(request)).encode()
    write(S/'OWNER.txt',owner)
    write(S/'REQUEST.txt',request)
    approval=b'fixture continuation only'
    amendment=b'fixture only'
    write(S/'OWNER_RESUME_10189.md',approval,0o400)
    write(S/'RESUME_10189.md',amendment,0o400)
    def adapt(s):
        return relocate(s).replace('29eb27333abf6faf8acdbd9e46715c0de14264a542bb57f272f6c805c992f416',H(manifest)).replace('a46e61aabe6c98016ba8e56c45d54c1030b5432a3fc37e25e006b4593358c125',files['ho_reader.py']).replace('ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5','e'*64).replace('fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010',H(original))
    a=adapt(SRC['auth']).replace('1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e',H(before)).replace('8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069',H(owner)).replace('0f0b9ee3366a949c522de7c671596a3c5b9f56be3188dc7814e596e60b11fe5d',H(request))
    write(O/'authority30.py',a)
    for name,x in SRC['outer'].items():
        x=adapt(x).replace('ad342d954318fee435ce5165c16cd0b086bdac9232d8eda625729904dc522b55',H(a.encode()))
        if name=='ordinary_site.py':x=x.replace("k.startswith(('/home/','/mnt/'))","k.startswith("+repr(str(tmp)+'/')+")")
        write(O/name,x)
    for n,x in SRC['pkg'].items():
        for folder in (O/'site',V/'lib/python3.10/site-packages',S/'reader_env/lib/python3.10/site-packages'):
            write(folder/'custody30'/n,adapt(x))
    for v in (V,S/'reader_env'):
        write(v/'pyvenv.cfg','home = '+str(py.parent)+'\ninclude-system-site-packages = true\n')
        (v/'bin').mkdir()
        (v/'bin/python').symlink_to(py)
    for n,x in SRC['pc'].items():write(pc/n,x)
    sys.path[:0]=list(map(str,(pc,O,O/'site')))
    import toy_sign as key,authority30 as A,pc_register30 as pcreg,resume_exchange as resume,exchange30 as X,config30,relay30
    import custody30
    from custody30.channel import birth
    role=key.Ed25519PrivateKey.generate()
    prior=key.Ed25519PrivateKey.generate().pk.hex()
    old_peer=C(dict(pid=os.getpid(),uid=os.getuid(),birth=birth(os.getpid()),owner=role.pk.hex(),counter=prior,
                    receiver=custody30.RECEIVER,bundle=H(manifest)))
    write(Path(old),old_peer)
    cfg=C(config30.rebind(original,files,'A'))
    write(S/'label_ac.json',cfg)
    release=A.release_bytes(H(cfg))
    write(S/'RELEASE',release)
    start=f'- 第 2 条前半 | PC 时刻 {tm} | 241 时刻 {tm} | 放行单 {H(release)} | 读取器 {files["ho_reader.py"]} | 封存清单 {"e"*64} | 目的 {se.EXTENDED}'
    write(S/'RELEASE.start_line',start)
    after=before+start.encode()+b'\n'
    log=pc/'mock.log'
    write(log,after)
    t=NS(log=log,before=before,after=after,owner=owner,request=request,start=start,manifest=manifest,work=pc,
         ev=A.FORMAL+'_launch/20261220T144254',identity=H(os.urandom(16)),independent_run=H(os.urandom(32)),
         original_sha=H(original),bundle=H(manifest),branch='A')
    t.plan=q6.Plan(t.independent_run,H(release),A.ORDER,A.LEAF,A.ROOT+'/WRITE_RECEIPT.json',
                   (A.FORMAL,A.ROOT,A.FORMAL+'_launch',A.SITE,A.CACHE),se.EXTENDED)
    line=H(start.encode())
    t.run_fields=dict(mode='real',run_dir=A.FORMAL,run_root=A.ROOT,config=A.SITE+'/label_ac.json',config_sha256=H(cfg),
      release=A.SITE+'/RELEASE',release_sha256=H(release),parent_sha256=files['ho_label.py'],
      evidence_program_sha256=files['ho_evidence.py'],shared_log_start_line_sha256=line)
    msgs=A.intents(t.plan,q6.deadline(None).isoformat())
    t.admin=C(dict(quota=se.QUOTA,issuer='Research10-PC operation witness',owner=H(owner),request=H(request),
      bundle=H(manifest),prior=H(before),start=line,identity=t.identity,run=t.independent_run,
      plan=A.opening(t,files,H(cfg)),branch='A',ev=t.ev,role_key=role.pk.hex(),counter_key=prior,config_sha=H(cfg),
      signed_intents=list(map(H,msgs)),run_fields=H(C(t.run_fields))))
    sigs=tuple(role.sign(m) for m in msgs)
    del role
    db=sqlite3.connect(pc/'test.sqlite',isolation_level='IMMEDIATE')
    db.executescript(SRC['schema']+pcreg.SCHEMA)
    with db:db.execute('INSERT INTO intent30 VALUES(?,?,?,?,4,?,?,NULL)',(se.QUOTA,t.admin,*msgs,*sigs))
    offer=dict(original_sha=H(original),bundle=H(manifest),branch='A',config_sha=H(cfg),release_sha=H(release))
    mount=C(dict(tools={str(py):H(py.read_bytes())},offers={'A':offer},origins=H(C([]))))
    write(O/'mount30.json',mount)
    x=adapt(SRC['dispatcher'])
    for var,value in [('ORDER_SHA',H(t.admin)),('PEER_SHA',H(old_peer)),('START_SHA',line),('APPROVAL',H(approval)),('AMENDMENT',H(amendment))]:
        row,=[r for r in x.splitlines() if r.startswith(var+'=')]
        x=x.replace(row,var+'='+repr(value))
    write(O/'dispatch_resume30.py',x)
    index={str(p.relative_to(S)):H(p.read_bytes()) for p in S.rglob('*') if p.is_file() and not p.is_symlink() and p.name!='peer.json'}
    write(S/'pins.json',C(index))
    g=dict(schedule=dict(branch='A',mount_sha=H(mount),review_sha=H(b'toy'),valid_until=(datetime.datetime.now().astimezone()+datetime.timedelta(minutes=10)).isoformat(),
            ram_bytes=24*2**30,gpu_mib=10240,evo_bytes=70000000000,home_bytes=2**30,cpu_min=1,effective_home=2**30,effective_evo=70000000000),
           prior_order=H(t.admin),old_peer_sha=H(old_peer),approval_sha=H(approval),accepted=None,identity=t.identity,
           run=t.independent_run,config_sha=H(cfg),release_sha=H(release),boot_id=Path('/proc/sys/kernel/random/boot_id').read_text().strip(),clock_tolerance_s=60)
    c=resume.Station(t,db,g,NS(authorized=lambda:log.read_bytes()==after))
    print('synthetic prefix+two old test signatures validated, before reader',flush=True)
    proc=subprocess.Popen(['/usr/bin/python3','-IBS',str(O/'dispatch_resume30.py')],cwd=O,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                           env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8','HOME':str(tmp),'CUDA_VISIBLE_DEVICES':''})
    c.origin=proc
    try:
        result=c.serve(proc.stdout,proc.stdin)
        proc.stdin.close()
        assert proc.wait(timeout=30)==0 and proc.stdout.read()==b''
        assert result[2]==(Path(A.ROOT)/'run/DONE.json').read_bytes()
        assert result[1]==(Path(t.ev)/'POST_EXIT.json').read_bytes()
        assert db.execute('SELECT count(*) FROM events30').fetchone()==(8,)
        assert db.execute('SELECT count(*) FROM counted').fetchone()==(2,)
        assert db.execute('SELECT count(*) FROM evaluation').fetchone()==(1,)
        assert db.execute('SELECT sig0,sig1 FROM intent30').fetchone()==sigs
        assert Path(old).read_bytes()==old_peer and (S/'continuation30.json').read_bytes()==C(c.continuation)
        print('synthetic only: original signatures preserved, one mock evaluation, two mock operations, eight frames, ordinary and closure bytes agree',flush=True)
    finally:
        proc.stdin.close()
        print('synthetic supervisor return',proc.wait(timeout=20),flush=True)
        for f in (Path(t.ev)/'console.log',Path(t.ev)/'check.log'):
            if f.exists():
                for ln in f.read_text(errors='replace').splitlines()[-18:]:
                    if 'File "' in ln or ln.startswith(('NOT OK','Traceback','ModuleNotFoundError','AttributeError','ImportError','RuntimeError','AssertionError','OSError','NameError','KeyError','SYNTHETIC')):
                        print('fixture',ln.replace(str(tmp),'TEMP')[:180],flush=True)
        db.close()
os.umask(0o077)
with tempfile.TemporaryDirectory(prefix='q6fixture_',dir='/tmp') as m:
    tmp=Path(m)
    run()
