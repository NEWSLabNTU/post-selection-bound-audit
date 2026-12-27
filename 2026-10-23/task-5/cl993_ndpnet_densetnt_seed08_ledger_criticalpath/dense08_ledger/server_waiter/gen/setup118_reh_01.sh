nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1017-16 rehearsal inputs on 118 (made by make_s16.py): stand-in weight (64 KiB random) and receipts in /home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/reh/R1 (valid)
# and R2 (checkpoint_sha256 with its first hex character changed); creates the NAS rehearsal parent /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_rehearsal_20261212. Reads no real file.
set -eu
python3 -B - <<'PY'
import hashlib, json, os
from pathlib import Path
cfg = json.loads(Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/handoff118_reh_H1.json').read_text())
reh = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212/reh'); reh.mkdir(exist_ok=False)
w = os.urandom(65536); d = hashlib.sha256(w).hexdigest()
for tag, digest in (('R1', d), ('R2', ('0' if d[0] != '0' else '1') + d[1:])):
    p = reh / tag; p.mkdir()
    (p / 'last.pt').write_bytes(w)
    rec = dict(exit_code=0, epoch=30, adam_max_step=727320, run=cfg['expected']['run'], checkpoint_sha256=digest, bytes=len(w), standin=True)
    (p / 'formal_20261008.complete.json').write_text(json.dumps(rec))
    print(tag, 'weight', d, 'receipt checkpoint_sha256', digest)
Path('/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_rehearsal_20261212').mkdir(exist_ok=False)
print('NAS rehearsal parent created', '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/dense08_handoff_rehearsal_20261212')
PY
