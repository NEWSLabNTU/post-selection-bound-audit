"""CL999G supplement 02: build launch/g2_04_receipts02_241.sh (deploy receipt_code_digests_02.py into join_build/code_g2
beside v01 and rerun section 1 on the same two h5_b1 receipts).  v01 and its record #6506 are kept.
usage: python -I -B make_g2_04.py G_DIR
"""
import base64
import hashlib
import sys
from pathlib import Path

G = Path(sys.argv[1])
name = 'receipt_code_digests_02.py'
data = (G / 'code' / name).read_bytes()
sha = hashlib.sha256(data).hexdigest()
payload = base64.encodebytes(data).decode('ascii')
script = f'''set -u
umask 077
# CL999G supplement 02, g2_04: section 1 rerun with extractor v02 (v01 skipped the entry_sha256 driver field).
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
J=/home/thsxw/cl999_glue_rehearsal/join_build
D="$J/code_g2"
R=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
if test -e "$D/{name}"; then echo "{name} exists, stop"; exit 4; fi
base64 -d > "$D/{name}" <<'B64'
{payload}B64
test "$(sha256sum -- "$D/{name}" | cut -d" " -f1)" = {sha} || {{ echo "extractor v02 MISMATCH, stop"; exit 4; }}
echo "extractor v02 {sha[:8]} MATCH"
sha256sum -- "$R/build_receipt.json" "$R/writer_identity.json"
"$PY" -I -B "$D/{name}" "$R/build_receipt.json" "$R/writer_identity.json" </dev/null
echo "extractor rc $?"
echo "== end $(date '+%F %T %z')"
'''
out = G / 'launch' / 'g2_04_receipts02_241.sh'
with open(out, 'x', newline='\n', encoding='ascii') as handle:
    handle.write(script)
print('wrote', out.name, hashlib.sha256(out.read_bytes()).hexdigest(), 'extractor', sha)
