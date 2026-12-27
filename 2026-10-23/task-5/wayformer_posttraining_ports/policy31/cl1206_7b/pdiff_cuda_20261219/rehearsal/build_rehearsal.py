"""Offline builder of the cuda:0 stand-in request. Opens pinned PC files only; no SSH, no study data. Writes with mode 'x'."""
import ast,hashlib,json,shlex
from pathlib import Path as P
Z=P(__file__).resolve().parent
W=Z.parents[1]
T=Z.parents[4]
PINS={
 W/'cl1273_full/preflight_r2.json':'8f4ab2afbc7c1f1fe1a0b33ffbbf24f8f56acf1f4b852161fc68672a62655f42',
 W/'cl1273_full/20261006.json':'6216c52857c0258b453b9a31ddc0f5b11136aa6c45433af47686d547a329d7de',
 W/'cl1273_full/PUBLIC_20261006.json':'1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f',
 W/'apply/actions.py':'6508c241e17ee653b075fc59e12d2042260ffe1d332ae12757aae3a280657e68',
 T/'cl977_heldout7b_blindfit_w0_w2/exec/cl977_s20261006.json':'531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41',
}
R='/home/thsxw/cl788/wfpdiff_cuda_standin'
NEED=7449      # AutoBot W5 threshold: 768 MiB measured worker peak + 6,681 MiB margin
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok,tag):
    if not ok:raise SystemExit('STOP %s'%tag)
def save(name,b):
    if isinstance(b,str):b=b.encode()
    with (Z/name).open('xb') as f:f.write(b)
    print('OUT',sha(b),len(b),name)
    return b
def pack(o):return (json.dumps(o,separators=(',',':'),sort_keys=True)+'\n').encode()
data={}
for p,h in PINS.items():
    raw=p.read_bytes()
    need(sha(raw)==h,p)
    print('IN ',h,p.name)
    data[p.name]=raw
old=json.loads(data['20261006.json'])
need(pack(old)==data['20261006.json'],'serialisation')
auto=json.loads(data['cl977_s20261006.json'])['runtime']
new=dict(old,runtime=dict(old['runtime'],device=auto['device'],device_name=auto['device_name'],cuda_visible_devices=auto['cuda_visible_devices']),run_root=R)
need(new['runtime']==auto,'runtime')
binding=pack(new)
cfg=json.loads(data['preflight_r2.json'])
need(dict(map(tuple,cfg['code']))==new['code'],'code table')
inputs=[x for x in cfg['inputs'] if x[0]==20261006]
need(len(inputs)==13 and len(cfg['inputs'])==39,'inputs')
need(cfg['files'][2][0]=='20261006.json' and cfg['files'][2][1]==sha(data['20261006.json']),'CL1273 binding')
keys=[x[1] for x in inputs[:6]]
need(all(k+'_sha256' in new['inputs'] for k in keys),'receipt keys')
public=json.loads(data['PUBLIC_20261006.json'])
need(list(public['input_sha256'])==keys and public['code_manifest_sha256']==cfg['manifest'],'receipt')
text=data['actions.py'].decode('utf-8')
body={n.name:ast.get_source_segment(text,n) for n in ast.parse(text).body if isinstance(n,ast.FunctionDef)}
consts='MANIFEST=%r\nKEYS=%r\nGPU_NAME=%r\nNEED_FREE_MIB=%d\nRUNTIME=%r\n'%(cfg['manifest'],keys,auto['device_name'],NEED,auto)
series=(Z/'series.template').read_text(encoding='utf-8')
doc,rest=series.split('\nimport ',1)
series=doc+'\n'+consts+'import '+rest
compare=(Z/'compare.template').read_text(encoding='utf-8')
need(compare.count('@@VERBATIM@@')==1,'marker')
compare=compare.replace('@@VERBATIM@@','# next two functions: verbatim from apply/actions.py '+PINS[W/'apply/actions.py'][:8]+'\n'+body['quintiles']+'\n'+body['pdiff_scores'])
compare=compare.replace('FRACTIONS=(10,20,50)\n','FRACTIONS=(10,20,50)\nOLD_PUBLIC=%r\n'%PINS[W/'cl1273_full/PUBLIC_20261006.json'])
stage=(Z/'stage.py').read_text(encoding='utf-8')
for src in (series,compare,stage):ast.parse(src)
files=[('series.py',save('series.py',series)),('compare.py',save('compare.py',compare)),('20261006.json',save('20261006.json',binding))]
cfg=dict(python=cfg['python'],packages=cfg['packages'],code=cfg['code'],manifest=cfg['manifest'],inputs=inputs,files=[[n,sha(v)] for n,v in files],
         gpu_name=auto['device_name'],need_free_mib=NEED,
         old_public=['/home/thsxw/cl788/cl1273_standin/20261006/public/standin1273_20261006/RECEIPT.json',PINS[W/'cl1273_full/PUBLIC_20261006.json']])
payload=b'\n===WFPDIFF===\n'.join([save('preflight.json',pack(cfg)),*(v for _,v in files)])
need(payload.count(b'===WFPDIFF===')==3,'separator')
start='nvidia-smi\nset -euo pipefail\numask 077\nulimit -c 0\n'
py='env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= '+cfg['python'][0]+' -IBS -c '
save('activate.sh',start+"builtin printf '%s' "+shlex.quote(payload.decode())+' | '+py+shlex.quote(stage)+' '+sha(payload)+'\n')
monitor="""import json,os,socket,time
from pathlib import Path
if socket.gethostname()!='newslab-server-241':raise ValueError('host')
p=Path('"""+R+"""/events.jsonl')
if p.resolve()!=p:raise ValueError('path')
rows=p.read_text().splitlines()
for row in rows:print(row,flush=True)
for leg in 'ab':
    g=p.with_name('gpu_%s.tsv'%leg)
    if g.is_file():
        t=g.read_text().splitlines()
        print('gpu',leg,len(t),t[-1] if t else '')
if json.loads(rows[-1])['event'] not in ('done','STOP'):
    os.getpgid(json.loads(rows[0])['pid'])
    print('runner present',time.time_ns())"""
ast.parse(monitor)
save('status.sh',start+'exec '+py+shlex.quote(monitor)+'\n')
print('RESULT: BUILT')
