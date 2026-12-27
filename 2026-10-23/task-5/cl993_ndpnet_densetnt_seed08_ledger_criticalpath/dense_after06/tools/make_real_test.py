"""Build scripts/test118_real_rows_<NN>.sh. Usage: make_real_test.py <NN>"""
import base64, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; F = {'compare_main_133.py': (H / 'code/compare_main_133.py').read_bytes(), 'real_rows_test.py': (H / 'tools/real_rows_test.py').read_bytes()}; assert not any(b'\r' in b for b in F.values())
s = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1175 section 3 item 1: the comparison program on real rows of 118 itself, processor only, no labels. The 133 .bin is not opened. New folder only. Deletes nothing.
set -eu; T=/home/thsxw/dense_checks118_20261214/after06_test_{nn}; M=/home/thsxw/dense_main118_20261214; Z=/home/thsxw/dense_n1zero118_20261213; test -e $T && {{ echo REFUSED_exists; exit 1; }}; mkdir $T; cd $T
''' + ''.join(f"base64 -d > {k} <<'B64'\n{base64.encodebytes(b).decode()}B64\n" for k, b in F.items()) + f'''sha256sum -c --quiet - <<'SUMS' && echo DIGESTS_OK
''' + ''.join(f'{hashlib.sha256(b).hexdigest()}  {k}\n' for k, b in F.items()) + '''SUMS
set +e; CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 timeout 600 /home/thsxw/cl820/cl823/venv/bin/python -B real_rows_test.py $T $M $Z/shards /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl $Z/entry /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay/densetnt_20261006_windows.jsonl $T/work 2>&1; echo "EXIT $?"; du -sh $T; date -Is
'''
(H / f'scripts/test118_real_rows_{nn}.sh').open('xb').write(s.encode()); print(hashlib.sha256(s.encode()).hexdigest(), len(s))
