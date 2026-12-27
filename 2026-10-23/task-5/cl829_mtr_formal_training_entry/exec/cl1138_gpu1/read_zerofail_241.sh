# read-only, 241: the zero segment of seed 06 whose check failed at 11:32
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1
echo "== log"; grep -vE '^\s*$' $R/run_s06_gpu1b/logs/06_seg_0750_1500_01.log | cut -c1-3500
echo "== queue"; grep -E 'ZQ_STOP|ZQ_STOP_ALL' $R/run_s06_gpu1b/queue.log | cut -c1-3500
echo "== claims"; ls -la $R/pkg/claims $R/pkg | grep -vE '\.py|\.json$|\.txt$' | head -n 40; for f in $R/pkg/claims/* $R/pkg/STOP_ALL; do [ -f $f ] && echo "$(basename $f): $(head -c 600 $f)"; done
echo "== out"; find $R/out/s06_zero -maxdepth 4 | head -n 40; find $R/out/s06_zero -name 'CHECK.jsonl' | head -n 1 | while read f; do wc -l $f; grep -c '"pass": true' $f; tail -n 2 $f | cut -c1-2500; done
echo READ_END
