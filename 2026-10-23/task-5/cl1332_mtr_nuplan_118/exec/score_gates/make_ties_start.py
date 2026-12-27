import hashlib
from pathlib import Path
HERE = Path(__file__).resolve().parent
body = (HERE / 'ties_mtr.py').read_text(encoding='utf-8')
d = hashlib.sha256(body.encode('utf-8')).hexdigest()
s = '''nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# label-free: replacements with equal stored Top-1 predictions, both formal ledgers.  CPU only; starts after the RANK runs so that the lab drive is not shared.
set -euo pipefail
umask 077
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
W=$G/ties_r1
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
test ! -e $W
mkdir $W
cd $W
cat > ties_mtr.py <<'EOF_T'
%sEOF_T
echo "%s  ties_mtr.py" | sha256sum -c --quiet && echo PACKAGE_OK
env CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $PY -B ties_mtr.py selftest
cat > chain_ties.sh <<'EOF_C'
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
until grep -q "rank 06 rc" $1/chain.log && grep -q "rank 07 rc" $1/chain.log; do sleep 10; done
echo "$(date -Is) ties start"
$2 -B ties_mtr.py $3/prod_formal_s06 ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10 10 ties_s06.json > ties_s06.out 2> ties_s06.err &
$2 -B ties_mtr.py $3/prod_formal_s07 3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15 10 ties_s07.json > ties_s07.out 2> ties_s07.err &
wait
echo "$(date -Is) $(tail -n 1 ties_s06.out) $(tail -n 1 ties_s06.err)"
echo "$(date -Is) $(tail -n 1 ties_s07.out) $(tail -n 1 ties_s07.err)"
echo "$(date -Is) TIES_END"
EOF_C
setsid nohup nice -n 15 bash chain_ties.sh $G $PY $L > chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
''' % (body, d)
out = HERE / 'remote/START_TIES_r1.sh'
out.open('x', encoding='utf-8', newline='\n').write(s)
print(out.name, hashlib.sha256(out.read_bytes()).hexdigest(), d)
