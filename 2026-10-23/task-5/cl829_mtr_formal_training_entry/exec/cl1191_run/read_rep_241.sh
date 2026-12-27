# CL1191 report, reading only, on 241: the eight rows of the curve arm, their receipts and host checks, and where each waiter stands
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "REP241 $(date -Iseconds)"; cd $X/out/s06_curves/amp3_3p0m; ls | tr '\n' ' '; echo; ls seg_0000_0750 | tr '\n' ' '; echo
for s in seg_*; do echo "ROW $s verified $(sha256sum < $s/SEG_VERIFIED.json | cut -d' ' -f1) bytes $(du -sb $s | cut -f1) check $(ls $s | grep -i -E 'host|check' | tr '\n' ' ')"; done; head -c 1500 seg_0000_0750/SEG_VERIFIED.json; echo
grep -E 'hostcheck|HOST_CHECK|PQ_|ZQ_VERIFIED|ZQ_CLAIM' $X/pos06/rows.log | cut -c1-330
for f in pos06/zero_g0.log pos06/release_g1.log pos06/pad_r2_job.log pos06/pad3_job.log s08/wait.log s08_share/share.log s08_share/dry.log; do echo "== $f"; tail -n 4 $X/$f | cut -c1-260; done
tail -n 4 $X/run_s06_gpu0/queue.log | cut -c1-260; ls $X/run_s06/claims | tr '\n' ' '; echo; grep -h "seg_0750_1500" $X/run_s06_gpu1b/queue.log | grep -E "VERIFIED|DONE" | cut -c1-900; tmux ls | grep mtr; nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader; df -B1 --output=avail /home | tail -1; echo "REP_END $(date -Iseconds)"
