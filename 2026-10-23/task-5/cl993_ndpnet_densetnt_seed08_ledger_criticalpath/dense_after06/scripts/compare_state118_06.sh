nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: state and result of the comparison of seed 20261006
W=/home/thsxw/dense_main118_20261214/compare133_20261006; date -Is; cat $W/run.log | cut -c1-200; p=$(pgrep -u "$(id -u)" -f compare_main_133.py | head -1); [ -n "$p" ] && grep rchar /proc/$p/io; grep -q COMPARE_END $W/run.log && { cat $W/out/result.json; echo; sha256sum $W/out/*; wc -l $W/out/over.csv; head -30 $W/out/over.csv; }
