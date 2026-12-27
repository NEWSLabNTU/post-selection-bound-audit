set -eu
# CL1166 section 2, on 241: a second instance of zero_queue.py on GPU1 beside the one that computes the certificate check and twin of seed 06 (measured there: 5 to 7 single actions per second,
# about 6 h for the twin). Same program, same table and claims, own name 241g1 and own work folder; it makes its own 32-window check first. No signal, nothing deleted, no labels.
umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; F=$R/fix_cert32_r2; W=$R/run_s06_gpu1b; echo "SEND_START $(date -Iseconds)"
cd $R/pkg; sha256sum -c --quiet --strict $F/PACKAGE_SHA256_R2.txt; echo PACKAGE_OK; [ ! -e $W ]; tmux has-session -t "=mtr06_gpu1_run"
if tmux has-session -t "=mtr06_gpu1b_run" 2>/dev/null; then echo REFUSED; exit 3; fi
[ "$(nvidia-smi -i 1 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 12288 ]; mkdir $W
/usr/bin/python3 -I -B - <<'P'
import json
R = "/home/thsxw/mtr_formal_241/cl1138_gpu1"
c = json.load(open(R + "/pkg/CONFIG_241.json"))
c.update(work=R + "/run_s06_gpu1b")
json.dump(c, open(R + "/fix_cert32_r2/CONFIG_241_GPU1B.json", "x"), indent=1, sort_keys=True)
P
cat > $F/run_241_gpu1b.sh <<'Q'
set -u; umask 077
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; F=$R/fix_cert32_r2; W=$R/run_s06_gpu1b
cd "$R/pkg" || exit 3
sha256sum -c --quiet --strict "$F/PACKAGE_SHA256_R2.txt" || { echo "RUN_REFUSED package digests"; exit 3; }
/usr/bin/python3 -I -B zero_queue.py 241g1 $F/CONFIG_241_GPU1B.json 2>&1 | tee -a "$W/queue.log"
echo "RUN_241_GPU1B_END rc ${PIPESTATUS[0]} $(date -Iseconds)" | tee -a "$W/queue.log"
Q
sha256sum $F/CONFIG_241_GPU1B.json $F/run_241_gpu1b.sh
tmux new-session -d -s mtr06_gpu1b_run -c $R/pkg "bash $F/run_241_gpu1b.sh"; echo "STARTED gpu1b $(date -Iseconds)"
for i in $(seq 1 25); do [ -s $W/queue.log ] && break; sleep 1; done; sleep 10; cut -c1-300 $W/queue.log; tmux ls | grep mtr
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "SEND_END $(date -Iseconds)"
