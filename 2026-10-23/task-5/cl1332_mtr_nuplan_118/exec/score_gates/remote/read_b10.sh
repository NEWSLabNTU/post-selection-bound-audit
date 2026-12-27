nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: chain lines after the smoke, B10 and cause summaries, tie counts, newest seed-08 replica
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
date -Is
grep -v smoke $G/chain.log | tail -n 8 | cut -c1-1200
for s in 06 07; do f=$G/b10_s$s/SUMMARY.json; [ -s $f ] && { echo "== b10 $s"; sha256sum $f; $PWD/none 2>/dev/null; tr -d '\n' < $f | sed 's/"over": \[.*\], *"program/"over": "cut", "program/' | cut -c1-2600; echo; }; ls $G/b10_s$s 2>/dev/null | grep -c part_; done
tail -n 6 $G/cause_r1/chain.log 2>/dev/null | cut -c1-1500
for s in 06 07; do f=$G/cause_r1/cause_s$s/SUMMARY.json; [ -s $f ] && { echo "== cause $s"; sha256sum $f; tr -d '\n' < $f | cut -c1-2600; echo; }; done
tail -n 4 $G/ties_r1/chain.log | cut -c1-900
for s in 06 07; do f=$G/ties_r1/ties_s$s.json; [ -s $f ] && { echo "== ties $s"; sha256sum $f; tr -d '\n' < $f | cut -c1-1800; echo; }; done
for f in $G/index_*.out; do [ -s $f ] && cat $f; done
ls -la --time-sync 2>/dev/null; find /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008 -maxdepth 1 -name '*.replica' -printf '%TY-%Tm-%Td %.8TT %f\n' | sort | tail -n 1
echo READ_DONE
