set -eu
nvidia-smi
python3 - <<'PY'
from pathlib import Path
import hashlib,json
ledgers={'20261006': {'dir': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006', 'done_sha256': 'b1cf235587bf4921e144330bccaf4606790c4338f219275a16142e000c0274f0', 'header_sha256': '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1', 'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5', 'index_sha256': 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9'}, '20261007': {'dir': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007', 'done_sha256': 'd631e180224c20cb6d57f0f0bbe277c398ef707499261c548e5681d41bf1abca', 'header_sha256': 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307', 'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5', 'index_sha256': 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb'}, '20261008': {'dir': '/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008', 'done_sha256': '46573bf9e75e218d58c88c32666ad82f53386cec25b83a2c61fb8459bc46e603', 'header_sha256': 'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c', 'identities_sha256': '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5', 'index_sha256': '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616'}}
for seed,info in ledgers.items():
 for filename,key in [('HEADER.json','header_sha256'),('INDEX.json','index_sha256')]:
  p=Path(info['dir'])/filename
  h=hashlib.sha256(p.read_bytes()).hexdigest()
  print('ledger',p,h,flush=True)
  assert h==info[key]
for rel in ['seed/'+s+'/ARM_GAINS.csv' for s in ledgers]+['joint/READINGS.json']:
 a=Path('/mnt/evo/thsxw/cl436_a_dev35_02/run')/rel
 f=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')/rel
 try: size=f.stat().st_size
 except FileNotFoundError: size=None
 print('formal_stat',rel,size,flush=True)
 print('rehearsal',rel,a.stat().st_size,hashlib.sha256(a.read_bytes()).hexdigest(),flush=True)
PY
