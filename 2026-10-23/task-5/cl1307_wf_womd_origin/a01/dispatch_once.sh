set -eu
date -Is
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = GPU-d675772b-2b14-5155-8855-14786b425f58
nvidia-smi -L | head -2 | grep -F 'MIG 7g.40gb' | grep -F 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
test -z "$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits)"
nvidia-smi -i 0 --query-gpu=memory.free,memory.used --format=csv,noheader
p=/home/thsxw/cl464/venv310/bin/python
test "$(sha256sum "$p" | cut -d' ' -f1)" = 03bb5d246e83c44204ef38044b062fdc46c2835881874e763c44c48b4304c490
df -B1 /tmp3/thsxw_wf/womd_v1
if tmux has-session -t '=WF-T-CL1307-a01' 2>/dev/null; then echo SESSION_EXISTS; exit 4; fi
umask 077
cd /tmp3/thsxw_wf/womd_v1
test ! -e "/tmp/tmux-$(id -u)/WFT1307a01"
/usr/bin/python3 -I -B -S - <<'PY'
import os,stat,hashlib,json,sys,csv,io,base64,zipfile,collections
from pathlib import Path
W=Path('/tmp3/thsxw_wf/womd_v1')
E=W/'wft_cl1307_entry'
H=lambda b:hashlib.sha256(b).hexdigest()
def need(x,msg):
    if not x:raise SystemExit('HOLD '+msg)
def absent():
    for nm in ('wft_cl1306_a01','WF-T-CL1307-a01.intent','WF-T-CL1307-a01.administrative.json'):
        need(not os.path.lexists(W/nm),'prior')
def check(get,full):
    absent()
    need(W.resolve()==W and W.stat().st_uid==os.getuid() and not (W.stat().st_mode&0o022),'root')
    paths={}
    modes=collections.Counter()
    def ident(p):
        s=p.lstat()
        return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    def pin(p,h=None,what='file'):
        s=p.lstat()
        need(stat.S_ISREG(s.st_mode) and p.resolve()==p and os.access(p,os.R_OK),what)
        need(not(s.st_mode & 0o022),what+' unsafe write')
        modes[(what,oct(s.st_mode&0o777))]+=1
        paths[p]=ident(p)
        if h is not None:
            with p.open('rb') as f:
                v=hashlib.sha256()
                for b in iter(lambda:f.read(1048576),b''):v.update(b)
            need(v.hexdigest()==h,what+' digest')
    record=W/'receipts/root_record/ROOT_RECORD_WOMD_LZF_v2.json'
    pin(record,'7ae5385b62eda772748e4eb21315edbbf546c1d257528d4b4f779187fbe2c350','v2')
    pin(record.with_name('ACCEPTANCE_BASIS_v2.txt'),'a240c5bc3144407f9cf1191be371ec1e6b180c1252549a70a2ee2315f58f6bb1','basis')
    frozen=json.loads(record.read_bytes())
    need(frozen['sources']['p10_receipt_sha256']=='af3329b4cd46d9c7c28f085c148038bd02afc9784a3d61314d9884af06530cb8','p10')
    rows=list(csv.DictReader(io.StringIO(get('ROOTS.tsv').decode('utf-8-sig')),delimiter='\t'))
    sizes=json.loads(get('roots.json'))
    need(len(rows)==len(frozen['roots'])==len(sizes)==100,'roots')
    for r,b in zip(rows,frozen['roots']):
        need(all(r[k]==b[k] for k in ('root_id','h5_dir','artifact_sha256')) and int(r['h_count'])==b['h_count'],'v2 row')
        h=Path(r['h5_dir'])/'0.h5';q=Path(r['identity_path']);d=h.with_name('DONE_LZF.json')
        z=sizes[r['root_id']]
        need(z['id_sha']==r['identity_original_sha256'],'id pin')
        pin(h,None,'H5');pin(d,z['done_sha'],'DONE');pin(q,z['id_sha'] if full else None,'SDC')
        need(paths[h][2]==z['bytes'] and json.loads(d.read_bytes())['h5_sha256']==r['artifact_sha256'],'size/done')
    count=0
    for s in (20261006,20261007,20261008):
        man=json.loads(get('P6_%s.json'%s))
        for r in man['files']:
            n=r['name'];p=Path(r['source'])
            if n.startswith('source/') and s==20261006:pin(p,r['sha256'],'source')
            if n.startswith('checkpoint/'):
                pin(p,r['sha256'] if full else None,'weight');need(paths[p][2]==r['bytes'],'size');count+=1
            if n.startswith('configs/womd-'):
                pin(p,r['sha256'],'config');cfg=json.loads(p.read_bytes())['fields']
                need(cfg['interpreter_path']['value']=='/home/thsxw/cl464/venv310/bin/python','interpreter')
                pth=cfg['site_pth_bindings']['value']
                lib=Path(pth['purelib'])
                need({a.name:H(a.read_bytes()) for a in lib.glob('*.pth')}==pth['files'],'pth')
    need(count==3,'models')
    import signal,fcntl
    seen=[]
    signal.signal(signal.SIGIO,lambda *_:seen.append(True))
    for p,before in paths.items():
        fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
        try:
            st=os.fstat(fd)
            need((st.st_dev,st.st_ino)==before[:2],'changed fd')
            fcntl.fcntl(fd,fcntl.F_SETOWN,os.getpid())
            try:
                fcntl.fcntl(fd,fcntl.F_SETLEASE,fcntl.F_RDLCK)
                fcntl.fcntl(fd,fcntl.F_SETLEASE,fcntl.F_UNLCK)
            except OSError as exc:
                raise SystemExit('HOLD lease errno=%s index=%s'%(exc.errno,list(paths).index(p)))
        finally:os.close(fd)
        need(not seen,'lease break')
    need(all(ident(p)==prev for p,prev in paths.items()) and not seen,'identity change or lease break')
    stamp=H(repr(sorted((str(p),v) for p,v in paths.items())).encode())
    print('BOUND',len(paths),'lease_ok',sorted(modes.items()),'stamp',stamp,flush=True)
    return stamp

def entry():
    need(E.resolve(strict=True)==E and E.stat().st_uid==os.getuid() and stat.S_IMODE(E.stat().st_mode)==0o700,'dir')
    manifest=(E/'FILES.json').read_bytes()
    need(H(manifest)=='002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe','files')
    m=json.loads(manifest);m['FILES.json']=H(manifest)
    dirs={str(Path(n).parent) for n in m}- {'.'}
    need(len(m)==34 and {str(a.relative_to(E)) for a in E.rglob('*')}==set(m)|dirs,'inventory')
    for n in set(m)|dirs:
        p=E/n
        s=p.lstat()
        need(s.st_uid==os.getuid() and p.resolve()==p,'owner')
        if n in dirs:need(stat.S_ISDIR(s.st_mode) and stat.S_IMODE(s.st_mode)==0o700,'subdir')
        else:need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and stat.S_IMODE(s.st_mode)==0o600 and H(p.read_bytes())==m[n],'entry sha')
    print('ENTRY 34/34 NO EXTRAS 0700/0600',H(manifest))
    return lambda n:(E/n).read_bytes()

need(check(entry(),False)=='2522f2715f1cd4ef4f329bc1a4c03c6b47cbebf5f90e805e4e3ff06a68b2285d','stamp')
PY
outer=$(cat <<'PY'
import sys,os,datetime as dt,subprocess as sp,shlex,hashlib,base64
def now():return dt.datetime.now(dt.timezone.utc).isoformat()
sp.run(['tmux','-L','WFT1307a01','set-option','-w','-t',os.environ['TMUX_PANE'],'remain-on-exit','on'],check=True)
args=shlex.split(sys.argv[1])
env=os.environ.copy()
env.update(dict(v.split('=',1) for v in args[:3]))
print('OUTER_START',now(),os.getpid(),flush=True)
p=sp.Popen(args[3:],env=env,stdin=sp.DEVNULL,stdout=sp.PIPE,stderr=sp.DEVNULL)
print('SUBMIT_PID',p.pid,flush=True)
data,_=p.communicate()
rc=p.returncode
print('RAW_EXIT',rc,now(),flush=True)
if rc==0:
    print('PUBLIC_SHA256',hashlib.sha256(data).hexdigest(),len(data),flush=True)
    for j in range(0,len(data),72):
        print('PUBLIC',base64.b64encode(data[j:j+72]).decode('ascii'),flush=True)
print('OUTER_END',now(),flush=True)
sys.exit(rc if rc>=0 else 128-rc)
PY
)
test -z "$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits)"
tmux -L WFT1307a01 -f /dev/null new-session -d -s WF-T-CL1307-a01 -x 160 -y 40 /usr/bin/python3 -I -B -S -c "$outer" 'CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=MIG-1f985427-c4d5-5325-8248-9d6294931ce8 CUBLAS_WORKSPACE_CONFIG=:4096:8 /home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/womd_v1/wft_cl1307_entry/submit.py 002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe ce1fa2612da7d71aec23c53dd66a60a74e130cb6da9ff1d099d862122fc5da1c'
date -Is
sleep 5
tmux -L WFT1307a01 display-message -p -t WF-T-CL1307-a01 '#{session_name} #{pane_pid} dead=#{pane_dead} status=#{pane_dead_status}'
tmux -L WFT1307a01 capture-pane -p -S - -t WF-T-CL1307-a01 | grep -E '^(OUTER_START|SUBMIT_PID|RAW_EXIT|OUTER_END|PUBLIC_SHA256) ' || true
if test -f WF-T-CL1307-a01.intent; then cat WF-T-CL1307-a01.intent; sha256sum WF-T-CL1307-a01.intent; fi
nvidia-smi -i 0 --query-compute-apps=pid,used_gpu_memory --format=csv,noheader
date -Is
