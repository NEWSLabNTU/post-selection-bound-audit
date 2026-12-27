"""code/config_133.json for CL1153. Values from my CL1118 records: whole-file digests and bytes (cl1118_ledger0N_01.txt), receipts (byte
copies in cl1118_inputs/receipts), weights (receipts). Refuses to overwrite."""
import hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; R = CP / 'n0_entry/records'; s256 = lambda b: hashlib.sha256(b).hexdigest()
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'; L = {}
acc = {'20261006': ['cl1092_readback06_final_01.txt'], '20261007': ['cl1092_readback07_final_01.txt'], '20261008': ['readback08_final_01.txt']}
for s in ('20261006', '20261007', '20261008'):
    t = (R / f'cl1118_ledger{s[-2:]}_01.txt').read_text(encoding='utf-8'); sha, path = re.search(r'^SHA ([0-9a-f]{64})  (\S+)$', t, re.M).groups(); n = int(re.search(r'^BEFORE (\d+) ', t, re.M)[1])
    rec = (CP / f'cl1118_inputs/receipts/receipt_{s}.json').read_bytes(); d = json.loads(rec); rs = re.search(r'^RECEIPT_SHA ([0-9a-f]{64}) ', t, re.M)[1]
    assert s256(rec) == rs and d['prediction_sha256'] == sha and d['sqlite_bytes'] == n and d['predictions'] == 3299254 and path.endswith(f'ledger_densetnt_{s}/predictions.sqlite')
    L[s] = dict(path=path, bytes=n, sha256=sha, receipt_sha256=rs, checkpoint_sha256=d['checkpoint_sha256'],
                acceptance=dict(readback_records=[dict(file=f, sha256=s256((R / f).read_bytes())) for f in acc[s]], input_list='DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md e8e254020d54166381a4282475c4c64efebe5df9fb27514f243525dfe3609509'))
cfg = dict(rows=3299254, ledgers=L, windows=dict(path=W + '/native_v1/windows.jsonl', sha256='7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'),
           actions_code=dict(path=W + '/entry/shared_actions.py', sha256='36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'))
p = H / 'code/config_133.json'; p.open('xb').write(json.dumps(cfg, indent=1).encode()); print(s256(p.read_bytes())); print(json.dumps({s: [v['sha256'][:12], v['bytes'], v['receipt_sha256'][:12]] for s, v in L.items()}))
