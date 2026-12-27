"""Writes w16_place4_241.sh: program and folder of the label-free pass with the final program, and the chain that starts it. Starts no pass itself: WAIT_CHAIN is there from the beginning."""
import base64, hashlib, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
def put(name, path):
    b = path.read_bytes()
    t = base64.encodebytes(b).decode()
    assert not re.search(r'\b(sudo|su|kill|pkill|rm)\b', t), name
    return "base64 -d > %s <<'END'\n%sEND\ntest \"$(sha256sum < %s | cut -c1-64)\" = %s\n" % (name, t, name, hashlib.sha256(b).hexdigest())
s = '''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
B=/mnt/evo/thsxw/cl1341_first_read_b07; C=/mnt/evo/thsxw/cl1341_first_read_b08; N=/home/thsxw/mtr_womd_first_read_4; H=/home/thsxw/mtr_womd_label_free_4
O=/home/thsxw/mtr_womd_first_read_2; K=/home/thsxw/mtr_womd_label_free_2
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
date '+%F %T'; df -BG --output=avail,target /home /mnt/evo | cat
test ! -e $N; test ! -e $H; mkdir $N; cp -r $B/code $N/code
find $N/code -type f -exec chmod 400 {} +; find $N/code -type d -exec chmod 500 {} +
cp $O/manifest_check.py $N/manifest_check.py
$P -B -s $N/manifest_check.py $N/code 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
diff -rq $O/code $N/code || true
$P -B -s $B/dress/make_free41.py $B/dress/FACTS_1.json 211cc5ca7eb2a0f1f381132301d3635f4f1b255d2cf6de4dfa86f0d708725f15 $H /mnt/evo/thsxw/mtr_womd_label_free_4_spare $N/code 72
cd $H
touch WAIT_CHAIN
''' + put('chain241.sh', R / 'dress/chain241_r3.sh') + put('govern241_r3.py', R / 'transfer/govern241_r3.py') + '''R=$(sha256sum < RELEASE.json | cut -c1-64); echo "RELEASE.json $R"
tmux -L cl1341free4 -f /dev/null new-session -d -s chain "bash $H/chain241.sh $H $R $N/code $B $C $O/code $K 2>&1 | tee $H/chain.txt"
sleep 2; tmux -L cl1341free4 ls; cat chain.txt; ls -la $H | cut -c1-100
'''
(R / 'dress/w16_place4_241.sh').write_text(s, 'utf-8', newline='\n')
