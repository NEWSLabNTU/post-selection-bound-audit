"""Writes d08_govern241.sh: puts the governor on 241 and starts it in tmux for the LIMIT file of my receiver."""
import base64, hashlib
from pathlib import Path
R = Path(__file__).resolve().parents[1]
b = (R/'transfer/govern241.py').read_bytes()
(R/'dress/d08_govern241.sh').write_text('''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl1341_transfer_code; cd $D
df -BG --output=avail /home | tail -1
test ! -e govern241.py
base64 -d > govern241.py <<'END'
%sEND
test "$(sha256sum < govern241.py | cut -c1-64)" = %s
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
tmux -L cl1341recv new-session -d -s govern "nice -n 19 $PY -u -IB $D/govern241.py $D/LIMIT 1 3 80 20 2099191 2099192 2099193 2>&1 | tee -a $D/govern.log"
sleep 50; tmux -L cl1341recv ls; cat govern.log; cat LIMIT; tail -n 1 receive_r3.log | cut -c1-300
''' % (base64.encodebytes(b).decode(), hashlib.sha256(b).hexdigest()), 'utf-8', newline='\n')
