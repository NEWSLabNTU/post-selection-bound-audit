"""CL1247 r2. PC one-shot per step, manual review between steps. No retry."""
from pathlib import Path
import sys,subprocess,hashlib,json,csv,re
V=Path(__file__).resolve().parent
D=V.parents[2]
T=D.parents[2]
F=D/'release_cl1204/final'
ssh=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
release=T/'cl1247_wayformer08_p7_gate/RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def match(p,w):
    got=sha(p)
    print('PC',p,'observed',got,'expected',w)
    assert got==w
assert __debug__
match(release,'eaaebcf6a19a69cded29eab90a5c97b821ec179d7dfdb14d7fae17a00c466833')
src={}
for line in release.read_text(encoding='utf8').splitlines():
    a=line.split(' | ')
    if len(a)!=4 or a[1] not in ('sha','exec'):continue
    p=T/a[2][3:]
    if p.relative_to(T).parts[0].startswith(('cl992_','cl1247_','cl1204_','cl1220_')):
        match(p,a[3])
        src[a[0]]=p
for l in (F/'SHA256SUMS.txt').read_text().splitlines():
    h,p=l.split('  ',1)
    match(Path(p),h)
rows=list(csv.DictReader(src['C48'].open(encoding='utf8'),delimiter='\t'))
names=['preflight','main_first_1_pause','main_first_2_start','main_first_3_resume','noise_from_ledger','rearm_chain']
files=[src[k] for k in ['C08','C19','C20','C21','C22','C23']]
def new(path,data):
    with path.open('xb') as f:f.write(data)
    print('FILE',path,sha(path))
def call(script,name):
    output=V/(name+'.txt')
    with output.open('xb') as f:
        print('SSH',name,script,sha(script),flush=True)
        proc=subprocess.run([sys.executable,'-I','-B','-X','utf8',str(ssh),'10.4.42.241','--timeout','900','--script',str(script)],stdout=f,stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL)
    t=output.read_text(encoding='utf8')
    print(t[-1400:])
    assert proc.returncode==0 and re.search(r'\[ssh_log\] #\d+ host=10\.4\.42\.241 rc=0\s*$',t)
    return t
def group(i):
    if i<=68:return -1
    if i==69:return 0
    return next(n for n in range(1,6) if '/s08_'+names[n]+'_package/' in rows[i]['241 target'])
def observe(n,label):
    script=V/'observe.sh'
    text=call(script,label)
    seen=[json.loads(l[4:]) for l in text.splitlines() if l.startswith('ROW ')]
    assert len(seen)==len(rows)==95
    table=V/(label+'.tsv')
    bad=[]
    with table.open('x',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])+['current','stage_expected','stage_match'],delimiter='\t')
        w.writeheader()
        for (i,path,x),r in zip(seen,rows):
            assert path==r['241 target']
            want=('ABSENT' if n==-2 else '0700') if i==33 else (r['SHA256'] if group(i)<=max(-1,n) else 'ABSENT')
            w.writerow(dict(r,current=x,stage_expected=want,stage_match=x==want,**{'post-placement':x if i>=69 and x!='ABSENT' else 'n/a'}))
            if x!=want: bad.append((path,x,want))
    print('PLACEMENT',n,sha(table),bad)
    assert not bad
    assert '1, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581,' in text
    assert 'PREDECESSOR completed' in text
    assert not re.search(r'"status":\s*"(failed|stopped|test_end)"|Traceback|CONFLICT ',text)
    for l in text.splitlines():
        if l.startswith('SPACE '):assert int(l.split()[-1])>=(130000000000 if '/home/' in l else 20000000000)
    return text
mode=sys.argv[1]
if mode=='prepare':
    code="""set -eu
date -Is
nvidia-smi --id=1 --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
tmux list-sessions -F 'SESSION #S' || true
python3 -B -I -S - <<'PY'
import hashlib,os,json,stat
from pathlib import Path
paths=%r
p=Path('/mnt/evo/thsxw/womd_eval/wf_p7_cl1020')
home=Path('/home/thsxw/wf_p7_cl1020')
for d in [p,home]:
    assert d.resolve()==d and d.is_dir() and os.access(d,os.W_OK|os.X_OK)
    s=os.statvfs(d)
    print('SPACE',d,s.f_bavail*s.f_frsize)
for i,name in enumerate(paths):
    f=Path(name)
    x='ABSENT'
    if os.path.lexists(f):
        if i!=32 and f.resolve()!=f:x='LINK'
        elif i==33 and f.is_dir(): x=format(stat.S_IMODE(f.stat().st_mode),'04o')
        elif f.is_file():
            h=hashlib.sha256()
            with f.open('rb') as b:
                for block in iter(lambda:b.read(4194304),b''):h.update(block)
            x=h.hexdigest()
        else:x='UNKNOWN'
    print('ROW',json.dumps([i,name,x]))
print('PREDECESSOR',json.loads(Path(paths[28]).read_bytes())['status'])
for d,pat in [(p,'*s08*'),(p/'RELEASE','*S08*'),(home/'sets','s08_*'),(p/'sets','s08_*')]:
    print('VISIBLE',d,sorted(x.name for x in d.glob(pat)))
for name in %r:
    root=p/name
    for leaf in ('events.jsonl','EXIT.json'):
        f=root/leaf
        if f.is_file():
            print('EVENTS',name,leaf)
            for l in f.read_text().splitlines()[-5:]:print(l[:1300])
PY
date -Is
"""%([r['241 target'] for r in rows],['s08_'+s for s in names[1:]]+['waiter_s08','handover_s08_main','waiter_s08_main','waiter_s08_later'])
    new(V/'observe.sh',code.encode())
    new(V/'parent.sh',b"""set -eu
date -Is
python3 -I -B -S - <<'PY'
from pathlib import Path
import stat
p=Path('/home/thsxw/wf_p7_cl1020/sets')
assert p.parent.resolve()==p.parent and p.parent.is_dir()
p.mkdir(mode=0o700)
assert p.resolve()==p and stat.S_IMODE(p.stat().st_mode)==0o700
print('CREATED',p,'0700')
PY
date -Is
""")
    sys.exit()
for name in ['observe.sh','parent.sh']:match(V/name,sys.argv[2 if name=='observe.sh' else 3])
if mode=='site':
    t=observe(-2,'initial')
    assert not re.search(r'^SESSION wfp7_s08|^VISIBLE .* \[.+\]',t,re.M)
    print('READY_FOR_PARENT')
    sys.exit()
n=int(mode)
assert 0<=n<=5
prior='initial' if n==0 else 'after'+str(n-1)
assert (V/(prior+'.tsv')).exists() and not (V/('send'+str(n)+'.txt')).exists()
if n==0:
    assert 'CREATED /home/thsxw/wf_p7_cl1020/sets 0700' in call(V/'parent.sh','parent')
t=observe(n-1,'before'+str(n))
if n==0:assert not re.search(r'^SESSION wfp7_s08|^VISIBLE .* \[.+\]',t,re.M)
else:assert ('SESSION wfp7_s08_'+names[n]+'\n') not in t
assert 'VISIBLE /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets []' in t
x=call(files[n],'send'+str(n))
assert not re.search(r'Traceback|^STOP|FAILED|"status":\s*"(failed|stopped)"',x,re.M)
if n==0:
    assert 'PREFLIGHT_RC 0' in x.splitlines()
    result,=[json.loads(l.split(' ',1)[1]) for l in x.splitlines() if l.startswith('PREFLIGHT_PASS ')]
    assert result['windows']==8 and result['epoch']==150 and result['finite'] is True and result['repeat_identical'] is True and result['checkpoint_sha256']==json.loads(src['C24'].read_bytes())['checkpoint_sha256']
else:
    for i,row in enumerate(rows):
        if group(i)==n:assert Path(row['241 target']).name+': OK' in x.splitlines()
t=observe(n,'after'+str(n))
if n: assert 'EVENTS s08_'+names[n]+' events.jsonl' in t
print('STAGE_OK',n,names[n])
