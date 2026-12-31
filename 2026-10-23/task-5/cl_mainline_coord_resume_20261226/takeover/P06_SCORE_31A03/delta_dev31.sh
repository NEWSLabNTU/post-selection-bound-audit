nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
export CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -c 'import json,sys,subprocess,hashlib,os
from pathlib import Path
sh=lambda x:hashlib.sha256(x).hexdigest()
def bound(name,expected):
 b=Path(name).read_bytes()
 if sh(b)!=expected:raise SystemExit('"'"'DIGEST_MISMATCH '"'"'+Path(name).name)
 return b
root=Path('"'"'/home/thsxw/cl829_mtr_scoring'"'"')
code=root/'"'"'delta_r1/delta_mtr_lock.py'"'"'
bound(code,'"'"'d3d5cba62afcf58a692c9427fdfb954d6e21725a674359eeefd3e55fa401cec4'"'"')
cfg=json.loads(sys.stdin.buffer.read())
for item in cfg['"'"'seeds'"'"']:
 a=json.loads(bound(item.pop('"'"'archive'"'"'),item.pop('"'"'ref'"'"')))['"'"'archive'"'"']
 assert a['"'"'formal'"'"']==item['"'"'formal_sha256'"'"'] and a['"'"'reads'"'"']==a['"'"'distinct'"'"']==2915
 folder=Path(item.pop('"'"'base'"'"'))
 item['"'"'receipt'"'"']=dict(path=str(folder/'"'"'RECEIPT.json'"'"'),sha256=a['"'"'formal_check'"'"']['"'"'receipt'"'"'])
 item['"'"'actions'"'"']=str(folder/'"'"'ACTIONS.jsonl'"'"')
 item['"'"'windows'"'"']=str(folder/'"'"'WINDOWS.jsonl'"'"')
work=root/'"'"'delta_mtr_dev_31'"'"'
work.mkdir(mode=0o700)
c=work/'"'"'CONFIG.json'"'"'
z=work/'"'"'DELTA_MTR.json'"'"'
data=json.dumps(cfg,separators=('"'"','"'"','"'"':'"'"'),sort_keys=True).encode()+b'"'"'\n'"'"'
c.write_bytes(data)
print('"'"'DELTA_START'"'"',sh(data),flush=True)
with (work/'"'"'exit.log'"'"').open('"'"'xb'"'"') as out:
 r=subprocess.run([sys.executable,'"'"'-B'"'"',str(code),str(c),sh(data),str(z)],stdout=out,stderr=subprocess.STDOUT)
if r.returncode:
 print('"'"'DELTA_EXIT'"'"',r.returncode,flush=True)
 raise SystemExit(r.returncode)
z.chmod(0o400)
b=z.read_bytes()
print('"'"'DELTA_LOCKED'"'"',sh(b),[r['"'"'n_records'"'"'] for r in json.loads(b)['"'"'seeds'"'"'].values()])' <<'DEV_CFG'
{"aggregator":{"path":"/home/thsxw/cl131/cl149_gate/ego_scorer.py","sha256":"2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"},"seeds":[{"seed":20261006,"formal_sha256":"dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed","index":"/home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s06/index","checkpoint_sha256":"d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb","archive":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/02_s06_score/02_s06_score.reconciliation.json","ref":"703cb0f6ee77e1b5b8871e1e89c3be1c520fe4286406213ac2e919d4dc340435","base":"/home/thsxw/cl829_mtr_scoring/dev0607_26/02_s06_score/formal"},{"seed":20261007,"formal_sha256":"cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0","index":"/home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s07/index","checkpoint_sha256":"298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b","archive":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/04_s07_score/04_s07_score.reconciliation.json","ref":"d43a424ad209b909f04042608e4e5c2cce7285dcd04531808e93649006146670","base":"/home/thsxw/cl829_mtr_scoring/dev0607_26/04_s07_score/formal"},{"seed":20261008,"formal_sha256":"cbf95aeb7f077289c711ac6d39c41cd71e3d46015b3206e5447878c0f60688eb","index":"/home/thsxw/cl829_mtr_scoring/dev08_c5_20261231_01/prod_formal_s08/index","checkpoint_sha256":"1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db","archive":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/06_s08_score/06_s08_score.reconciliation.json","ref":"e932cb4ecd0caa03bccd02a5c3a5f9848554d3b086c57883092142b8e81fbc25","base":"/home/thsxw/cl829_mtr_scoring/dev0607_26/06_s08_score/formal"}]}
DEV_CFG
