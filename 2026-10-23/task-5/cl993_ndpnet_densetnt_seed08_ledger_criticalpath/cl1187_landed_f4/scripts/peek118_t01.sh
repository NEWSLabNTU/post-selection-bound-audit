nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: how far the r7 test t01 is, and what the main rewrite does now that the all-window checks have stopped
date -Is; T=/home/thsxw/dense_checks118_20261214/round03/tests/t01; for c in 0 1 2 3; do o=$(ls -d $T/out/c00${c}_* 2>/dev/null); echo "== $o $(wc -w < $T/lists/c00$c.txt) windows"; ls -la --time-sort=yes $o 2>/dev/null | cut -c20-120 | tail -5; tail -2 $o/kd.log 2>/dev/null | cut -c1-200; tail -2 $o/ptu.log 2>/dev/null | cut -c1-300; done; ls $T/done
ps -u thsxw -o etimes,pcpu,args | grep round03 | grep -v grep | cut -c1-190
