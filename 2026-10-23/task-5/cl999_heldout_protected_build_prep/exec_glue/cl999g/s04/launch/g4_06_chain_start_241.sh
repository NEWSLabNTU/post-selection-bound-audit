set -u
umask 077
# CL999G supplement 04/05, g4_06: start in the background (nohup) under join_build:
#   make_standins_g4.py (synthetic labels; reads the r2 dev package and the label-free dev ledgers/handoffs)
#   -> rehearse_g4.py (A, A', B1-B6, C on stand-ins) -> handcheck_g4.py.  Each step runs only if the previous exits 0.
# No real held-out H5, no real label; ROOT=join_build/g4 must not exist.
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
avail=$(df -Pk /home | tail -1 | awk '{print $4}')
test "$avail" -gt 104857600 || { echo "less than 100 GiB free on /home, stop"; exit 4; }
J=/home/thsxw/cl999_glue_rehearsal/join_build
W=/home/thsxw/cl999_ho7b_decision
R3=$W/code_r3
P=/home/thsxw/cl999_glue_rehearsal/r2/private
I=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=$J/code_g4
for t in "$J/g4" "$J/g4_chain.out" "$J/g4_chain.sh"; do
  if test -e "$t"; then echo "target exists: $t, stop"; exit 4; fi
done
cat > "$J/g4_chain.sh" <<CHAIN
set -u
umask 077
echo "chain start \$(date '+%F %T %z')"
"$PY" -I -B "$C/make_standins_g4.py" "$R3" "$P" /home/thsxw/cl131 "$I" "$J/bound" "$W/code_g1/inputs" "$J/g4" </dev/null
rc=\$?; echo "make_standins rc \$rc \$(date '+%F %T %z')"; test \$rc = 0 || exit \$rc
"$PY" -I -B "$C/rehearse_g4.py" "$C" "$J/g4" "$PY" </dev/null
rc=\$?; echo "rehearse rc \$rc \$(date '+%F %T %z')"
"$PY" -I -B "$C/handcheck_g4.py" "$J/g4" </dev/null
echo "handcheck rc \$? \$(date '+%F %T %z')"
echo "chain end \$(date '+%F %T %z')"
CHAIN
sha256sum -- "$J/g4_chain.sh"
cat "$J/g4_chain.sh"
nohup setsid bash "$J/g4_chain.sh" > "$J/g4_chain.out" 2>&1 < /dev/null &
echo "started pid $!"
sleep 5
ps -o pid,ppid,etime,cmd -u thsxw | grep -v grep | grep "g4_chain\|make_standins_g4" || true
head -20 "$J/g4_chain.out"
echo "== end $(date '+%F %T %z')"
