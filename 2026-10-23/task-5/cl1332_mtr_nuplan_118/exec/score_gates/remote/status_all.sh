nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: one-line states of my label-free gates and of the newest seed-08 replica
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
grep -v smoke $G/chain.log | cut -c1-900
cat $G/cause_r1/chain.log $G/ties_r1/chain.log 2>/dev/null | cut -c1-1900
for f in $G/rank_s0?.json.out $G/b10_s0?.out; do [ -s "$f" ] && echo "$(basename $f): $(tail -n 1 $f | sed 's/"over": \[.*\], "program/"program/' | cut -c1-1500)"; done
for f in $G/*.err $G/cause_r1/*.err $G/ties_r1/*.err $G/b10_s0?/*.err $G/cause_r1/cause_s0?/*.err; do [ -s "$f" ] && echo "ERR $f: $(tail -n 2 $f | cut -c1-300)"; done
ls -l --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002 2>/dev/null | grep 'ckpt.replica$' | awk '{print $6, substr($7,1,8), $9}' | sort | tail -n 1
echo STATUS_DONE
