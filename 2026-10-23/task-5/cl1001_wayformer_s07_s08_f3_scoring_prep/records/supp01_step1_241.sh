set -u
echo "== nvidia-smi (first command)"
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
date '+%F %T %z'
echo "== df /home (bytes) for /home/thsxw/cl1001_placebo_rehearsal_01"
df -B1 --output=avail,target /home | tail -1
ls -ld /home/thsxw/cl1001_placebo_rehearsal_01 2>&1
echo "== registered access code: check_split"
C=/home/thsxw/cl131/formal_s20261007/code/cl131/common.py
sha256sum $C
grep -n "def check_split" -A40 $C
echo "== H5Truth"
S=/home/thsxw/cl131/formal_s20261007/code/cl131/scoring.py
sha256sum $S
grep -n "class H5Truth" -A25 $S
echo "== 06 full paired rehearsal synthetic inputs (names and sizes only)"
ls -l /home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/ | head -40
