nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS - <<'AB_METER_PC'
import hashlib,json,math,os,re,stat,subprocess,sys,time
from pathlib import Path
ROOT=Path('/home/thsxw/cl436_womd_reader/p12_29j')
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
CMD,EXE,REL,ID=('/home/thsxw/cl436_womd_reader/p12_29j/29k/launch_ab_29k.sh', 'b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b', '33abf84bdad64c32b8fa2162f59ffbe69ad93556e78ecd529dfa01b9cfbd9884', 'AB29K01')
ADMIN=ROOT/('admin_'+ID)
LABELS=('total','read','project-and-draw')+tuple(
 w+'/'+stage for w in ('AB','none','A','B') for stage in ('generate','fit-combine','fixed','profile'))
def need(b):
 if not b: raise ValueError()
def digest(b):return hashlib.sha256(b).hexdigest()
def dumps(o):return json.dumps(o,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
PIN=digest(dumps([CMD,EXE,REL,ID]))
def checked(p,folder=False):
 s=p.lstat()
 need((stat.S_ISDIR if folder else stat.S_ISREG)(s.st_mode) and p.resolve(strict=True)==p and
      s.st_uid==os.getuid() and not s.st_mode&0o077)
def pairs(items):
 d=dict(items)
 need(len(items)==len(d))
 return d
def get(name):
 p=ADMIN/(name+'.json')
 checked(p)
 raw=json.loads(p.read_bytes(),object_pairs_hook=pairs)
 need(raw.pop('bind')==PIN)
 return raw
def collect():
 need(os.getuid()==os.geteuid()==1000090 and os.uname().nodename.split('.')[0]=='newslab-server-241')
 checked(ROOT,True)
 checked(ADMIN,True)
 need((ROOT.stat().st_dev,ROOT.stat().st_ino)==(2065,36447371))
 end=get('end')
 need(end['start_ns']==get('began')['start_ns']==1798513749380972203)
 need(type(end['rc']) is int)
 doc=ADMIN/'CL436_INPUT_ADMIN.json'
 if not doc.exists():return dict(present=False)
 checked(doc)
 need(doc.stat().st_size<16384)
 x=json.loads(doc.read_bytes(),object_pairs_hook=pairs)
 need(set(x)=={'cell','stage','code','open_roles'} and x['cell']=='AutoBot')
 allowed={     'issued-config', 'issued-code-manifest', 'issued-feature-inputs', 'issued-s0-runtime',     'issued-cache-count', 'issued-member-digest', 'cache-roster-fields', 'independent-fold-axis',     'independent-history-axis', 'issued-header', 'ledger-roster-fields', 'original-ledger-axis',     'ledger-menu-size', 'index-shard-identity', 'duplicate-index-shard', 'shared-physical-path',     'second-physical-open', 'issued-shard-digest', 'shard-columns', 'final-original-support',     'read-ab-already-consumed', 'custody-result', 'member_changed_during_read', 'member_not_regular',     's0_full_digest', 's0_full_order', 's0_full_coverage', 's0_native_layout', 'member_digest',     'shard_name', 'cache_identity', 'fold_cache_index', 'physical', 'fit-order',     'axis-pins', 'anchor', 'anchor-order', 'no-replacement', }|{'ok','input-or-output-io','engine-or-input-error','interrupted'}
 need(x['code'] in allowed and x['stage'] in ('source-bind','label-free-read','common-cpu','owner-return'))
 members={('shared',j):1 for j in ('cache_index','folds','history')}
 for seed in (20261006,20261007,20261008):
  for role in ('header','index','identities'):members[seed,role]=1
  if seed!=20261008:members[seed,'s0_features']=1
  members[seed,'shard']=5858
 totals={}; expect={(s,r,q):n for (s,r),n in members.items() for q in ('attempt','opened')}
 for y in x['open_roles']:
  need(set(y)=={'count','seed','role','status'})
  k=y['seed'],y['role'],y['status']
  need(k in expect and k not in totals and type(y['count']) is int and 0<y['count']<=expect[k])
  totals[k]=y['count']
 return dict(present=True,stage=x['stage'],code=x['code'],role_match=totals==expect,
             attempted=sum(n for k,n in totals.items() if k[-1]=='attempt'),
             opened=sum(n for k,n in totals.items() if k[-1]=='opened'))
try:
 data=dict(attempt=ID,bind=PIN,scope=collect())
except Exception:
 data=dict(attempt=ID,state='ADMIN_HOLD')
print(dumps(data).decode('ascii'),flush=True)
raise SystemExit(int('scope' not in data))
AB_METER_PC
