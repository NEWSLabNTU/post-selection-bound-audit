nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
exec /home/thsxw/cl820/cl823/venv/bin/python -IBS -X utf8 - <<'END_FLAGS'

import hashlib,json,stat,os,sys,socket
from pathlib import Path
class Reject(Exception):pass
def need(ok,code):
    if not ok:raise Reject(code)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x,pretty=False):
    return (json.dumps(x,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode()
def obj(b,pretty=False):
    x=json.loads(b)
    need(type(x) is dict and b==enc(x,pretty),'format')
    return x
def read_one(path):
    p=Path(path)
    need(p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode),'file')
    ident=lambda s:(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        start=os.fstat(f.fileno())
        need(stat.S_ISREG(start.st_mode) and ident(start)==ident(p.lstat()),'identity')
        buf=f.read()
        need(len(buf)==start.st_size and ident(start)==ident(os.fstat(f.fileno()))==ident(p.lstat()),'stability')
        return buf
def check(binding,get):
    rv=get('review.json')
    need(sha(rv)==binding['proof'],'review_pin')
    x=obj(rv)
    need(x['stage']=='D01' and x['parents']=={} and enc(x['case'])==enc(binding['case']),'case')
    need(type(x['rc']) is int and x['rc']==binding['rc']==3 and x['state']=='criteria_stop','original_exit')
    need(type(x['workers']) is int and x['workers']==3 and enc(x['worker_rc'])==enc([0,0,0]),'worker')
    sm=get('result/SUMMARY.json')
    need(sha(sm)==x['summary'],'summary_pin')
    m=obj(sm,True)
    need(m['gate']=='B10_CAUSE' and m['program_sha256']==binding['program'] and m['labels_read'] is False and
         m['job_sha256']==binding['case']['job'] and m['orders_sha256']==binding['case']['orders'] and
         m['b10_detail_sha256']==binding['detail'],'summary_identity')
    need(type(m['workers']) is int and type(m['parts']) is int and m['workers']==m['parts']==x['workers'] and
         enc(m['worker_rc'])==enc(x['worker_rc']),'worker')
    bits=m['rules']
    names=['D1','D2','D3','D4']
    need(type(bits) is dict and list(bits)==names,'rule_ids')
    need(all(type(bits[k]) is bool for k in names),'native_bool')
    need(m['status']=='fail','status')
    need(not all(bits.values()),'contradiction')
    return dict(stage='D01',status='verified_stop',rules={k:bits[k] for k in names})
ROOT=Path('/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_D01')
def run():
    try:
        need(socket.gethostname()=='newslab-118-server' and sys.executable==BOUND['python'],'host')
        data=check(BOUND,lambda k:read_one(ROOT/k))
    except Exception as err:
        print('D01_FLAGS_STOP',str(err) if isinstance(err,Reject) else type(err).__name__,flush=True)
        return 1
    print('D01_FLAGS',json.dumps(data,sort_keys=True,allow_nan=False),flush=True)
    return 0

BOUND={'case': {'group': 'DEV08_CAUSE28_R2', 'seed': 20261008, 'checkpoint': '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db', 'job': 'e9bc3a149eda6c384e4ab3c10c7f8c70fdc3e69a0127b6759e899a7fc05eb017', 'model_program': '468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262', 'orders': 'f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6', 'gate': '15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5', 'inputs': '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931', 'stamped_by': 'D01'}, 'program': 'c9d7f0dcf2be3c20af88304d3df76c1cc89f1e18e511b7abc4846d89200767d9', 'detail': '3076be7dda416054145566296cb3b909833bf4eba42b132b3a55e57bf1903b21', 'python': '/home/thsxw/cl820/cl823/venv/bin/python', 'proof': 'e8b2e295e5a9897bb425a0f861d136014cbb591f9ec788e8df2818556a830ba0', 'rc': 3}
sys.exit(run())
END_FLAGS
