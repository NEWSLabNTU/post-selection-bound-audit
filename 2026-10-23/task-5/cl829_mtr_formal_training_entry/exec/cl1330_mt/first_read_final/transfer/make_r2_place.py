import base64
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parent
b = (X / 'receive241_r2.py').read_bytes()
(X / 't08_r2_241.sh').write_text("""nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl1341_transfer_code; cd $D
base64 -d > receive241_r2.py <<'END'
%s
END
test "$(sha256sum < receive241_r2.py | cut -c1-64)" = %s
touch STOP
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
cat > next_r2.sh <<'NEXT'
#!/bin/bash
# waits until the first receiver has ended at the end of its piece, then goes on with the second version
cd /home/thsxw/cl1341_transfer_code
until grep -q ' EXIT ' receive.log; do sleep 3; done
mv STOP STOP_of_r1
NEXT
echo "exec nice -n 19 ionice -c 2 -n 7 $PY -u -IB receive241_r2.py $D/PLAN_TRANSFER_r1.json" >> next_r2.sh
tmux -L cl1341recv new-session -d -s recv2 "bash $D/next_r2.sh 2>&1 | tee -a $D/receive_r2.log"
sleep 2; tmux -L cl1341recv ls; cat next_r2.sh | tail -3; cat /home/thsxw/cl1341_cv_rules_count/count.txt; date -Is
""" % (base64.encodebytes(b).decode().strip(), sha256(b).hexdigest()), 'utf-8', newline='\n')
