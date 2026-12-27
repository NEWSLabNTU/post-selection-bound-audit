import base64
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parent
b = (X.parent / 'numbers/cv_rules_count41.py').read_bytes()
t = """nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
date -Is; df -B1G --output=avail,target /home
tail -4 /home/thsxw/cl1341_transfer_code/receive.log | cut -c1-600
D=/home/thsxw/cl1341_cv_rules_count; mkdir $D; cd $D
base64 -d > cv_rules_count41.py <<'END'
%s
END
test "$(sha256sum < cv_rules_count41.py | cut -c1-64)" = %s
I=/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
C=/home/thsxw/cl829_mtr_first_read_trial_a03/code
test "$(sha256sum < $C/ledger41.py | cut -c1-64)" = 4c2e7578f2a4da7a0405cfb2eea3c8e0ba38b5297cc8983454ba75c008f396a9
ls -ld $I; ls $I | head -8; realpath $I
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
tmux -L cl1341count new-session -d -s count "cd $D && CUDA_VISIBLE_DEVICES= OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 19 ionice -c 2 -n 7 $PY -B -s cv_rules_count41.py $C $I/INPUT.json a49f206229739486bee1567cd0300d64d11fe94b0aac3d77d8259a358b1b4390 $I/SELECTION.json 630de8a26781af773940f4c108bb6bab512b44056e968cdc1b889b0d5084b34e $I 5858 3247 2>&1 | tee count.txt; echo ended >> ended.txt"
sleep 15; cat count.txt; date -Is
""" % (base64.encodebytes(b).decode().strip(), sha256(b).hexdigest())
(X / 't06_count241.sh').write_text(t, 'utf-8', newline='\n')
