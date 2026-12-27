import base64
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parent
b = (X / 'receive241_r3.py').read_bytes()
(X / 't10_r3_241.sh').write_text("""nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
date '+%%F %%T'; uptime
S="2099191 2099192 2099193"
rate() { for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done > /dev/shm/cl1341_a; sleep 10; for p in $S; do awk -v p=$p '{print p,$14+$15}' /proc/$p/stat; done | paste -d' ' /dev/shm/cl1341_a - | awk '{print $1,"processor %%",($4-$2)/10}'; }
D=/home/thsxw/cl1341_transfer_code; cd $D
tail -n 2 receive_r2.log | cut -c1-400
echo "S5 now"; rate
base64 -d > receive241_r3.py <<'END'
%s
END
test "$(sha256sum < receive241_r3.py | cut -c1-64)" = %s
echo 40 > LIMIT
touch STOP
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat > next_r3.sh <<'NEXT'
#!/bin/bash
# waits until the second version has ended (after the ledger it is reading), then goes on with the third
cd /home/thsxw/cl1341_transfer_code
until grep -q ' EXIT ' receive_r2.log; do sleep 3; done
mv STOP STOP_of_r2
NEXT
echo "exec nice -n 19 ionice -c 2 -n 7 $PY -u -IB receive241_r3.py $D/PLAN_TRANSFER_r1.json" >> next_r3.sh
tmux -L cl1341recv new-session -d -s recv3 "bash $D/next_r3.sh 2>&1 | tee -a $D/receive_r3.log"
sleep 2; tmux -L cl1341recv ls; tail -n 2 next_r3.sh; cat LIMIT
echo "== b01"; tail -n 6 /home/thsxw/cl1341_first_read_b01/probe/console.txt | cut -c1-200; ls /home/thsxw/cl1341_first_read_b01/probe/FINISHED 2>&1 | tail -1
ps -eo user,pcpu,comm --sort=-pcpu | head -8; date '+%%F %%T'
""" % (base64.encodebytes(b).decode().strip(), sha256(b).hexdigest()), 'utf-8', newline='\n')
