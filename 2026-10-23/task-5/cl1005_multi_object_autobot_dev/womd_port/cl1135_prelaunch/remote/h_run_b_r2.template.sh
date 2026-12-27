nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135; V=$W/v4
[ -e $D/pre_b_r2 ] || [ -e $D/preflight_b_r2.py ] && { echo "STOP: exists"; exit 3; }
F=$(/usr/bin/nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); [ "$F" -ge 8192 ] || { echo "STOP card $F"; exit 3; }
umask 077; echo '__B64__' | base64 -d > $D/preflight_b_r2.py
[ "$(sha256sum $D/preflight_b_r2.py | cut -c1-64)" = __SHA__ ] || { echo "STOP: digest"; exit 4; }
cat > $D/run_b_r2.sh <<RUN
. $V/env.sh
cd $V
ionice -c2 -n7 nice -n 19 python -B $D/preflight_b_r2.py $V $W/cfg_v4/config_real.json 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77 6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588 $D/pre_b_r2 > $D/pre_b_r2.log 2>&1
echo "\$(date -Iseconds) preflight_b_r2 rc=\$?" | tee $D/pre_b_r2.rc
RUN
date -Iseconds
tmux new-session -d -s wmo_cl1135_b_r2 "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $D/run_b_r2.sh"
for i in $(seq 1 54); do [ -e $D/pre_b_r2.rc ] && break; sleep 10; done
cat $D/pre_b_r2.rc; grep "P[123]_\|run_reached\|PREFLIGHT\|Error\|warmup" $D/pre_b_r2.log | cut -c1-900
