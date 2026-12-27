nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: local copies, the local chain, worker states
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
ls -la $G/local_r1 2>/dev/null | awk '{print $5, $6, $7, $8, $9}' | tail -n 14
cat $G/local_r1/chain.log 2>/dev/null | cut -c1-400
grep -v smoke $G/chain.log | tail -n 3 | cut -c1-1500
echo "parts 06: $(ls $G/b10_s06 | grep -c part_) 07: $(ls $G/b10_s07 2>/dev/null | grep -c part_)"
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | tr '\n' ';'; echo
p=$(pgrep -u "$(id -u)" -f "gate_evidence_mtr.py b10-worker" | head -1); [ -n "$p" ] && echo "first worker rchar $(awk '/rchar/{print $2}' /proc/$p/io) $(ls -l /proc/$p/fd | grep -o '/home/.*' | grep -v worker_ | head -1 | cut -c1-120)"
echo LOOK_DONE
