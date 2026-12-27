set -eu
export PATH=/usr/bin:/bin LC_ALL=C
/usr/bin/python3 -IBS - <<'PY'
import os,sys,socket,subprocess as sp,datetime as dt,shutil,re,json,hashlib
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.geteuid()==os.getuid()==1000090
uid='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
row=sp.check_output(['nvidia-smi','-i','0','--query-gpu=uuid,pci.bus_id,driver_version','--format=csv,noheader'],timeout=6).decode().strip().split(', ')
assert row[0]==uid and re.fullmatch(r'[0-9a-fA-F]{8}:[0-9a-fA-F]{2}:[0-9a-fA-F]{2}\.0',row[1])
start=int(dt.datetime.fromisoformat('2026-12-15T17:15:42+08:00').timestamp())
end=int(dt.datetime.now().timestamp())
print('device',*row,'range',start,end,flush=True)
kernel=Path('/sys/module/nvidia/version')
print('driver_module',kernel.read_text().strip() if os.access(kernel,os.R_OK) else 'unknown')
j=shutil.which('journalctl')
if j:
    pci=re.escape(row[1][4:-2].lower())
    match='(?i)(?:'+pci+'(?:\\.0)?(?![0-9a-f.])|'+uid+')'
    args=[j,'--system','--no-pager','--since=@'+str(start),'--until=@'+str(end),'--output=json','--output-fields=MESSAGE','--grep='+match,'_TRANSPORT=kernel']
    try:
        a=sp.run(args,capture_output=True,timeout=10)
        err=a.stderr.lower()
        denied=any(s in err for s in (b'permission',b'not seeing',b'access denied',b'insufficient'))
        totals=dict(matches=0,xid=0,reset=0,driver=0,related_fault=0)
        for line in a.stdout.splitlines():
            msg=json.loads(line)['MESSAGE'].lower()
            totals['matches']+=1
            for k,pattern in [('xid',r'\bxid\b'),('reset','reset|reinit'),('driver','driver|nvrm|nvidia'),('related_fault','fault|error|failed|aer:|fallen off|timeout|ecc|unrecoverable')]:
                totals[k]+=int(bool(re.search(pattern,msg)))
        ok=not err and (a.returncode==0 or (a.returncode==1 and not a.stdout))
        print('kernel_scope',json.dumps(dict(rc=a.returncode,permission_warning=denied,diagnostic=bool(err),coverage='not established',visible=totals if ok else None)))
    except (ValueError,KeyError,TypeError,sp.TimeoutExpired,OSError) as e:
        print('kernel_scope unavailable',type(e).__name__)
else:print('kernel_scope unavailable')
p=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
code="""import sys,sysconfig,importlib.metadata as md,json
names={'torch','numpy','nvidia-cudnn-cu12','nvidia-cublas-cu12','nvidia-cuda-runtime-cu12'}
found={}
for n in sorted(names):
 found[n]=[d.version for d in md.distributions(name=n,path=[sysconfig.get_path('purelib')])]
print(json.dumps([list(sys.version_info[:3]),found],sort_keys=True))"""
b=sp.run([str(p),'-IBS','-c',code],capture_output=True,timeout=10)
print('metadata_only',b.returncode,b.stdout.decode().strip() if b.returncode==0 else 'unknown')
PY
