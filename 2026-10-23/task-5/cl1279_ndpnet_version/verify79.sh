set -eu
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
export CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -Is
"$A/venv/bin/python" -B - "$A" <<'PY'
from pathlib import Path as P
import hashlib,sys,json,datetime as dt,re,sqlite3
meta=[{"seed":"20261006","database":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006/predictions.sqlite","log":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/ndp06_formal_20261209/production.log","log_sha256":"1c1c369ffba94070789bbc2fb3b3d2cb521ab070b4b14eb8f9e534d4685ae97e","exit_path":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/ndp06_formal_20261209/exit.txt","receipt":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006/receipt.json","receipt_sha256":"c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9","adapter":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/entry/predict_ledger_243_ndpnet.py","adapter_sha256":"0c6702b56b373afb6a42fcba80d0589b51cd4a829e26aabb23ca614fcd6966d9","checkpoint_sha256":"acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b","launch":"RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh","index":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/native_v1/windows.jsonl","index_sha256":"7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90","history_tsv":"s06_a/history.tsv","pc_directory":"s06_a"},{"seed":"20261007","database":"/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/predictions.sqlite","log":"/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/runtime_s07_formal_20261210/run.log","log_sha256":"baad4dcd2bace7577317c63dd56a3bfb85ff531871839c0ba2e2941e8e4c2fc4","exit_path":"/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/runtime_s07_formal_20261210/exit.txt","receipt":"/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007/receipt.json","receipt_sha256":"2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96","adapter":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/entry/predict_ledger_243_ndpnet_s07_progress.py","adapter_sha256":"c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2","checkpoint_sha256":"6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e","launch":"RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh","index":"/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/native_v1/windows.jsonl","index_sha256":"7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90","history_tsv":"s07_a/history.tsv","pc_directory":"s07_a"},{"seed":"20261008","database":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008/predictions.sqlite","log":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/production.log","log_sha256":"0f6c9bc66f35b194dcc016310e0b734196eb0accda2219e114681b2187eceafb","exit_path":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/exit.txt","receipt":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/ledger_ndpnet_20261008/receipt.json","receipt_sha256":"3a19ff0f93e96840f3e074bbba69da40d1b88de57adfc728c8cfe50dca4d1dfb","adapter":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/entry/predict_ledger_243_ndpnet_s07_progress.py","adapter_sha256":"c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2","checkpoint_sha256":"91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17","launch":"RUN_NDP08_243_FORMAL_CL1017.sh","index":"/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/native_v1/windows.jsonl","index_sha256":"7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90","history_tsv":"s08_a/history.tsv","pc_directory":"s08_a"}]
J=P('/mnt/disk1/thsxw/cl1167_ndpnet_repeat243')
A=P(sys.argv[1])
def sh(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def when(p):return dt.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat()
def match(p,want):
 h=sh(p)
 print('PIN',p,h,h==want,flush=True)
 if h!=want: raise ValueError(str(p))
def ck(k):return J/'weights'/k if k!='20261008' else P(str(A)+'_s08_20261211')/'weights'
for r in meta:
 k=r['seed']
 for name in ('log','adapter','receipt'):
  p=P(r[name]);match(p,r[name+'_sha256'])
 p=P(r['log']);lines=p.read_text(errors='replace').splitlines()
 print(k,when(p),'lines',len(lines),'version records',[(i+1,m.group(0)) for i,z in enumerate(lines) for m in re.finditer(r'(?i)(torch|cuda|python|cuDNN)[\s_:=/"v-]{1,10}[\d.+a-z-]{3,21}',z)][:8])
 db=sqlite3.connect('file:'+r['database']+'?mode=ro&immutable=1',uri=True)
 m={k:json.loads(v) for k,v in db.execute('select key,value from metadata')}
 db.close()
 print(k,'runtime keys',sorted(x for x in m if re.search('torch|version|cuda|python',x,re.I)))
 assert m['seed']==int(k) and m['checkpoint_sha256']==r['checkpoint_sha256'] and m['action_table_sha256']==r['index_sha256'] and m['rehearsal']==False
match(J/'code/expected.json','bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260')
match(J/'code/n0_ledger_r4.py','b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461')
e=json.loads((J/'code/expected.json').read_bytes())
for r in meta:
 k=r['seed']
 f=e['ndpnet'][k]
 match(ck(k)/'epoch32.ckpt',r['checkpoint_sha256'])
 match(ck(k)/'training_config.json',e['absolute'][str(P(f['path']).parent/'training_config.json')])
print('inputs',sh(A/'native_v1/windows.jsonl'))
print('SYSTEM cuda libs',list(P('/usr/lib/python3/dist-packages/torch/lib').glob('*cuda*')))
PY
for py in /usr/bin/python3 "$A/venv/bin/python"; do
  "$py" -B -c 'import torch;print("BUILD",torch.__file__,torch.__version__,torch.version.cuda,torch.backends.cuda.is_built(),torch.cuda.is_available())'
done
