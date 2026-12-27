"""Build scripts/test118_store_01.sh: puts nas_store.py and test_store.py into JC/storage_test and runs the test at lowest priority, CPU only."""
import base64, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; O = '/home/thsxw/dense_checks118_20261214/storage_test'; L = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203'; s = []
for n in ('nas_store.py', 'test_store.py'):
    b = (H / 'code' / n).read_bytes(); s += [f"base64 -d > $O/{n} <<'B64'", base64.encodebytes(b).decode().rstrip(), 'B64', f'echo "{hashlib.sha256(b).hexdigest()}  $O/{n}" | sha256sum -c']
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1187 section 2 item 3 on 118: test of the storage module on the lab drive. New folders only: {O} and <NAS>/cl1187_dense_checks118/storage_test_01. Reads one copy of a zero-amplitude result. Deletes nothing. Start only after the CL1188 job ended.
set -eu; O={O}; NAS={L}; tail -1 /home/thsxw/dense_main118_20261214/cl1188_delete/delete.log | grep -q " DELETE_END rc=0 " || {{ echo NOT_YET; exit 1; }}; mkdir $O
''' + '\n'.join(s) + f'''
df -B1 --output=avail,target / /home/thsxw/labdrive_home | tail -2; cd $O; set +e
nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B test_store.py $NAS/cl1077_dense_n1zero118/runs/20261006_s00_20261213T121409_a1/N1_0.sqlite eebc0942b15bee471fedcdd1c1f7f97ab3a26f661ad8a04e8519d6ff61cb5a48 $NAS/cl1187_dense_checks118/storage_test_01 2>&1; echo "EXIT $?"
df -B1 --output=avail / | tail -1; ls -la $NAS/cl1187_dense_checks118/storage_test_01; tail -3 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200
'''
(H / 'scripts/test118_store_01.sh').open('xb').write(t.encode()); print('written')
