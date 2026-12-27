"""CPU walk of check_main.py on real rows on 118: the five NDPNet zero-arm runs of CL1147 B (entry r4, main:0, 95 windows) against the S0 rows of CL1147 A; then single violations. Writes only under cl1148_ctrain/tmp_diag. Usage: make_checker_walk.py <NN>"""
import base64, hashlib, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; b = (H / 'code/check_main.py').read_bytes(); f = H / f'scripts/checker_walk118_{sys.argv[1]}.sh'
f.open('xb').write(f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CPU only, read only on every input; the rows of NDPNet stand in for DenseTNT's, the same entry r4 wrote them
date -Is; export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
O=/home/thsxw/cl1148_ctrain/tmp_diag/checker_walk_{sys.argv[1]}; mkdir -p /home/thsxw/cl1148_ctrain/tmp_diag; mkdir $O || exit 1
base64 -d > $O/check_main.py <<'B64'
{base64.encodebytes(b).decode().strip()}
B64
echo "{hashlib.sha256(b).hexdigest()}  $O/check_main.py" | sha256sum -c
PY=/home/thsxw/cl820/cl823/venv/bin/python; B=/home/thsxw/cl1147_118_abd; T=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1/windows.jsonl
E=b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461; W=acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b; ls -d $B/runs/a_*; S=$B/runs/a_20261006_p1/S0_0.sqlite
go() {{ n=$1; shift; $PY -B $O/check_main.py "$@" $O/$n.json > $O/$n.txt 2>&1; echo "CASE $n exit $? $(tail -1 $O/$n.txt | cut -c1-1300)"; }}
for k in 0 1 2 3 4; do go real_b$k ndpnet 20261006 $B/runs/b_$k $B/lists/b_$k.txt $S $T $E $W; done
go other_window_list ndpnet 20261006 $B/runs/b_0 $B/lists/b_1.txt $S $T $E $W
go other_seed ndpnet 20261007 $B/runs/b_0 $B/lists/b_0.txt $S $T $E $W
go other_model densetnt 20261006 $B/runs/b_0 $B/lists/b_0.txt $S $T $E $W
go s0_of_other_seed ndpnet 20261006 $B/runs/b_0 $B/lists/b_0.txt $B/runs/a_20261007_p1/S0_0.sqlite $T $E $W
date -Is
'''.encode()); print(f)
