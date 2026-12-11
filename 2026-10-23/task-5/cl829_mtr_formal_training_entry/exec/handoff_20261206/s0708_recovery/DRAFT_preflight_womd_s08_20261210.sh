set -eu
T=/home/thsxw/mtr_formal_241
P="$T/evo_nas_cuda_recovery16"
W="$T/f08a0001"
if test -e "$T/f708/s20261007/launch.json"; then prior="$T/f708"; else prior="$T/f707"; fi
python3 -B - "$prior" "$P" "$W" <<'PY'
import hashlib,json,sys
from pathlib import Path
prior,p,w=map(Path,sys.argv[1:])
s=json.loads((prior/'serial_exit.json').read_bytes())
r=json.loads((prior/'s20261007/seed_complete.json').read_bytes())
e=r['run_end_record']
assert s['exit_code']==0 and 20261007 in s['completed_seeds']
assert e['terminal_state']=='finished' and e['completed_epochs']==e['target_epochs']==40
assert r['chain_epochs']==list(range(1,41)) and r['replicas_with_native_readback_receipts']==40
f=p/'TARGET_NAS_PARSE_RECEIPT.json'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='0a5147ee614880b0beeda7f88ce1053586ffda1b0159632a9f6515cbdfb79df7'
j=next(v for v in json.loads(f.read_bytes()) if v['seed']==20261008)
assert j['mode']=='train'
cfg=Path(j['config']['path'])
assert hashlib.sha256(cfg.read_bytes()).hexdigest()==j['config']['sha256']=='5b40b2b9c5592789affcd5d1eba5425fd9d9c9a9e2322524ea8de349cc5940ac'
c=json.loads(cfg.read_bytes())
assert not w.exists() and not Path(c['fields']['output_dir']['value']).exists()
print('S08_PRELAUNCH_BINDINGS_PASS')
PY
nvidia-smi -i GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 --query-gpu=uuid,pci.bus_id,memory.free --format=csv,noheader,nounits
