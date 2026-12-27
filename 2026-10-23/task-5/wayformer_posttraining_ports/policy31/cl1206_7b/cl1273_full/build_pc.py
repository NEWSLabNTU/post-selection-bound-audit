"""Offline fixed-request builder. No SSH, project imports or study files."""
import ast,csv,hashlib,io,json,re,shlex
from pathlib import Path as P
Z=P(__file__).resolve().parent
T=Z.parents[3]
D=T/'cl1273_wayformer_full_standin'
R='/home/thsxw/cl788/cl1273_standin'
C='/home/thsxw/cl788/wf1206/code/'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,tag):
    if not ok:raise ValueError(tag)
def get(p,h):
    b=p.read_bytes()
    need(sha(b)==h,p)
    return b
def save(name,b):
    if isinstance(b,str):b=b.encode()
    with (Z/name).open('xb') as f:f.write(b)
    print(name,len(b),sha(b))
    return b
def pack(o):return (json.dumps(o,separators=(',',':'),sort_keys=True)+'\n').encode()
def readtab(i):return list(csv.DictReader(io.StringIO(data[i].decode('utf-8-sig')),delimiter='\t'))
def literal(i,name):
    return next(ast.literal_eval(n.value) for n in ast.parse(data[i]).body if isinstance(n,ast.Assign) and n.targets[0].id==name)
spec=get(D/'DISPATCH_CL1273_WF241_FULL_STANDIN_r2.md','2af96f7dc733fa84fd631056e9db82a17d09eb7f207e3b4b85b31851bb281188')
gate=get(D/'CLAIMS_DISPATCH_CL1273_WF241_FULL_STANDIN_r2.txt','abc66ef5de47d5a11bfbbb9f4261e93a127a80127bdd2eb40fdc54867d074429')
need(gate.strip().endswith(b'RESULT: PASS') and sha(spec).encode() in gate.splitlines()[1],'gate')
pins={int(i):(T/p,h) for i,p,h in re.findall(r'^C(\d+) \| (?:sha|exec) \| T5\\(.+) \| ([a-f0-9]{64})\s*$',spec.decode(),re.M) if int(i)<25}
data={i:get(*pair) for i,pair in pins.items()}
t=json.loads(data[21]);prev=json.loads(data[23])
manifest=sha(data[4])
code=[[v[66:],v[:64]] for v in data[4].decode().splitlines()]
old={r['target']:r for r in readtab(16)}
live=readtab(15)
need(len(code)==len(readtab(5))==43 and prev['manifest_sha256']==manifest,'manifest')
for (n,h),r in zip(code,readtab(5)):
    target=C+n
    need(n==r['path'] and h==r['CL1271_current']==old[target]['final']==prev['files'][target][0] and r['CL1258_row']==old[target]['row'],n)
    need({x['seed'] for x in live if x['path']==target and x['observed_sha256']==h}==set(t['systems']),n)
need(t['python']==prev['python'] and t['shell']==sha(data[13]) and t['launcher']==sha(data[19]),'identity')
rt=readtab(22); packages=[]
need(len(t['packages'])==166 and len(rt)==333 and rt[0]['target']==t['python'][0] and rt[0]['planned_sha']==t['python'][2] and all(r['result']=='MATCH' and r['measured_sha']==r['planned_sha'] for r in rt),'runtime')
for (name,v,h),a,b in zip(t['packages'],rt[1::2],rt[2::2]):
    folder=a['target'].split('/')[-2]
    need(a['planned_sha']==h and a['package']==name and a['version']==v and a['target']==b['record_target'] and b['target']==a['target'][:-6]+'METADATA',name)
    packages.append([name,v,folder,h,b['planned_sha']])
roles=literal(9,'INPUT_FILES')
keys=[x[2][:-7] for x in roles]
features=literal(11,'FEATURE_FILES_OPENED')[1:]
need(len(roles)==6 and len(features)==7,'roles')
files={};inputs=[]
h5=json.loads(data[6])['labels']['h5_path']
need('READ | 241 | '+h5 in spec.decode().splitlines(),'stat')
for i in (6,7,8):
    b=json.loads(data[i]);seed=b['system'];key=str(seed)
    system=t['systems'][key]
    need(seed==20261000+i and system['binding']==sha(data[i]) and b['code']==dict(code) and system['manifest']==manifest and b['fixture'] is None,key)
    need([b[k] for k in ('publish_delay_s','publish_period_s','max_runtime_s')]==[900,900,28800] and sum(x[2] for x in b['expected_fold_counts'])==2915,key)
    a=b['inputs']
    need(set(a['features_files'])==set(features) and a['ledger_dir']=='/home/thsxw/cl812_s%02d_rehearsal_01/ledgers/formal'%i,key)
    for path,n,h in roles:inputs.append([seed,h[:-7],a[path]+('/'+n if n else ''),a[h]])
    for n in features:inputs.append([seed,'feature/'+n,a['features_dir']+'/'+n,a['features_files'][n]])
    b.update(mode='standin',labels=dict(kind='standin',family='A',label_seed=1273),run_root=R+'/'+key)
    files[key+'.json']=pack(b)
worker=data[10].decode().splitlines()
need(worker[231].strip()=='lf = inputs.LabelFree(PC, FV, LG, HC, b, system)' and worker[246].strip()=="need(device_name == rt['device_name'])",'runtime excerpt')
loader=(Z/'load.template').read_text().replace('@@RUNTIME@@','\n'.join(worker[236:247]))
series='MANIFEST='+repr(manifest)+'\nKEYS='+repr(keys)+'\n'+(Z/'series.template').read_text()
stage=(Z/'stage.py').read_text()
for source in (loader,series,stage):ast.parse(source)
files={'series.py':series.encode(),'load.py':loader.encode(),**files}
for n,raw in files.items():save(n,raw)
cfg=dict(python=t['python'],packages=packages,code=code,manifest=manifest,inputs=inputs,files=[[n,sha(v)] for n,v in files.items()])
payload=b'\n===CL1273===\n'.join([save('preflight.json',pack(cfg)),*files.values()])
save('INPUTS_39.tsv','seed\trole\ttarget\tsha256\n'+''.join('\t'.join(map(str,row))+'\n' for row in inputs))
start='set -euo pipefail\numask 077\nulimit -c 0\n'
py='env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= '+t['python'][0]+' -IBS -c '
statcode="""import os,socket,stat,sys,time
if socket.gethostname()!='newslab-server-241':raise ValueError('host')
s=os.stat(sys.argv[1],follow_symlinks=False)
if not stat.S_ISREG(s.st_mode):raise ValueError('type')
print('stat',time.time_ns(),sys.argv[1],s.st_size,s.st_mtime_ns,s.st_ino,flush=True)"""
save('stat.sh',start+'exec '+py+shlex.quote(statcode)+' '+h5+'\n')
save('activate.sh',start+"builtin printf '%s' "+shlex.quote(payload.decode())+' | '+py+shlex.quote(stage)+' '+sha(payload)+'\n')
monitor="""import json,os,socket,time
from pathlib import Path
if socket.gethostname()!='newslab-server-241':raise ValueError('host')
p=Path('/home/thsxw/cl788/cl1273_standin/events.jsonl')
if p.resolve()!=p:raise ValueError('path')
rows=p.read_text().splitlines()
for row in rows:print(row,flush=True)
if json.loads(rows[-1])['event'] not in ('done','STOP'):
    os.getpgid(json.loads(rows[0])['pid'])
    print('runner present',time.time_ns())"""
save('status.sh',start+'exec '+py+shlex.quote(monitor)+'\n')
