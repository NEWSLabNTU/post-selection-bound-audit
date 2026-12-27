nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
# CL1017-16 rehearsal C2 input on 133 (made by make_s16.py): copy the H1 handoff from the NAS into /var/tmp/thsxw_dense08_root_20261211/dryrun/chain_rehearsal_01/C2/handoff and
# change the first hex character of the receipt's checkpoint_sha256; handoff.json is rewritten to match the changed receipt
# bytes, so the only fault is receipt digest != weight digest. Writes only under /var/tmp/thsxw_dense08_root_20261211/dryrun/chain_rehearsal_01/C2.
set -eu
python3 -B - <<'PY'
import hashlib, json
from pathlib import Path
src = Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_rehearsal_20261212/H1'); out = Path('/var/tmp/thsxw_dense08_root_20261211/dryrun/chain_rehearsal_01/C2/handoff'); out.mkdir(parents=True, exist_ok=False)
man = json.loads((src / 'handoff.json').read_bytes())
w = (src / man['weight_name']).read_bytes(); rec = json.loads((src / man['receipt_name']).read_bytes())
d = rec['checkpoint_sha256']; rec['checkpoint_sha256'] = ('0' if d[0] != '0' else '1') + d[1:]
rb = json.dumps(rec).encode()
(out / man['weight_name']).write_bytes(w); (out / man['receipt_name']).write_bytes(rb)
man.update(receipt_bytes=len(rb), receipt_sha256=hashlib.sha256(rb).hexdigest(), note='rehearsal C2: receipt digest changed by one character')
(out / 'handoff.json').write_text(json.dumps(man, indent=2))
print('C2 handoff', out, 'weight', hashlib.sha256(w).hexdigest(), 'receipt checkpoint_sha256', rec['checkpoint_sha256'])
PY
