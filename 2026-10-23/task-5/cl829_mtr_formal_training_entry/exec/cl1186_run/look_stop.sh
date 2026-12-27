# read-only, 241: the stop of the zero row 750-1500 at 13:55, in full, with the stored numbers of the window
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "READ $(date -Iseconds)"; grep 'ZQ_STOP\|ZQ_LEFT' $X/run_s06_gpu1b/queue.log | tail -n 3 | cut -c1-2500; echo ==; cat $X/run_s06/STOP_ALL; echo; ls $X/run_s06 $X/run_s06/claims | tr '\n' ' '; echo
L=$X/run_s06_gpu1b/logs/06_seg_0750_1500_02.log; grep -vE '^NOISE_START|^\s*$|Warning' $L | tail -n 4 | cut -c1-2500
S=$(ls -d $X/out/s06_zero/zero/writing_241g1/seg_0750_1500); echo "SEG $S"; find $S -maxdepth 2 | head -n 30; wc -l $X/run_s06_gpu1b/ledgers/*/*/LEDGER.jsonl 2>/dev/null
find $S $X/run_s06_gpu1b/ledgers -name '*.jsonl' -printf '%s %p\n' | head; tail -n 2 $X/run_s06/queue.log | cut -c1-200; tail -n 1 $X/pos06/rows.log | cut -c1-200; nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader; echo READ_END
