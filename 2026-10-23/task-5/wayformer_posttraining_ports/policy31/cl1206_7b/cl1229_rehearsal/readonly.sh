set -eu
envroot=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
exe="$envroot/bin/python"
if [ ! -e "$exe" ]; then echo INTERPRETER_MISSING; exit 2; fi
resolved=$(readlink -f "$exe")
case "$resolved" in "$envroot"/*) ;; *) echo OUTSIDE; exit 3;; esac
digest=$(sha256sum "$resolved")
echo "$digest"
[ "$digest" = "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  $resolved" ] || exit 4
CUDA_VISIBLE_DEVICES='' "$exe" -IBS - <<'PY'
import sys,os,hashlib,pathlib,json,socket,importlib.metadata as md,datetime
P=pathlib.Path
root=P('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
def emit(*row): print(json.dumps(row))
def inspect(p):
 try:
  if p.resolve()!=p:return 'SYMLINK_DEFERRED'
  if not p.stat().st_mode:return 'UNKNOWN'
  if not p.is_file():return 'NONFILE'
  return hashlib.sha256(p.read_bytes()).hexdigest()
 except FileNotFoundError:return 'MISSING'
 except OSError as e:return 'ERROR_'+str(e.errno)
emit('host',socket.gethostname(),datetime.datetime.now().astimezone().isoformat(),sys.executable,sys.version)
for path in ['/home/thsxw/cl788/wf1206/sign.json', '/home/thsxw/cl788/wf1206/launch241.py', '/home/thsxw/cl788/wf1206/20261006.json', '/home/thsxw/cl788/wf1206/plan.md', '/home/thsxw/cl788/wf1206/20261007.json', '/home/thsxw/cl788/wf1206/20261008.json', '/home/thsxw/cl788/wf1206/code/cl449/__init__.py', '/home/thsxw/cl788/wf1206/code/cl449/codefiles.py', '/home/thsxw/cl788/wf1206/code/cl449/receipt.py', '/home/thsxw/cl788/wf1206/code/cl449/wire.py', '/home/thsxw/cl788/wf1206/code/cl449/supervisor.py', '/home/thsxw/cl788/wf1206/code/cl449/worker.py', '/home/thsxw/cl788/wf1206/code/cl449/realbind.py', '/home/thsxw/cl788/wf1206/code/cl449/inputs.py', '/home/thsxw/cl788/wf1206/code/cl449/truth.py', '/home/thsxw/cl788/wf1206/code/cl449/fitcore.py', '/home/thsxw/cl788/wf1206/code/cl449/pdiff.py', '/home/thsxw/cl788/wf1206/code/cl449/seal.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl240_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl243_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl244_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl245_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl247_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl248_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl253_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl259/cl259_core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/__init__.py', '/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/core.py', '/home/thsxw/cl788/wf1206/code/frozen/cl162v12/cl162/features_v1.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/__init__.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/cache_build.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/common.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/invariants.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/ledger.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/lw_report.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/model_adapter.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/native_rows.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/predictor_quality.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/scoring.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/semantics.py', '/home/thsxw/cl788/wf1206/code/frozen/cl131/cl131/speed.py', '/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/__init__.py', '/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/adapter.py', '/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/history.py', '/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/ledger.py', '/home/thsxw/cl788/wf1206/code/frozen/wfledger/wfledger/storage.py', '/home/thsxw/cl788/wf1206/code/frozen/scorer/ego_scorer.py', '/home/thsxw/cl788/wf1206/code/frozen/scorer/reference_predictors.py', '/home/thsxw/cl788/wf1206/code/launch/blindfit_launch.sh']:
 emit('project',path,inspect(P(path)))
lib=root/'lib/python3.10/site-packages'
if lib.resolve()!=lib:raise ValueError('unexpected library path')
for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
 p=dist._path
 if p.resolve()!=p or not p.is_relative_to(root):raise ValueError('unexpected distribution path')
 meta=p/'METADATA' if (p/'METADATA').is_file() else p/'PKG-INFO'
 mh=inspect(meta)
 if len(mh)!=64:raise ValueError('metadata unavailable')
 emit('package',str(p),dist.metadata['Name'],dist.version,inspect(p/'RECORD'),str(meta),mh)
emit('complete')
PY
