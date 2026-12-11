nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r4: the median re-forecast crosses 24 h per seed (R measured ~400 rows/s => each positive partition ~1.9 h).
# Write a STOP record: the running r_20261006 worker does not check STOP (only YIELD) and finishes its pass; stage.sh then
# refuses v_20261006 (rc 7) and the chain halts at the stage boundary.  Nothing else changes.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
date -Ins
grep -E "R 20261006 [0-9]+ windows" $T/work/logs/r_20261006.log | tail -n 2
echo "$(date -Ins) median re-forecast over the 24 h per-seed line: gate R runs at about 400 rows/s (2,750 windows, 1,109,766 rows in 2,771 s), so each positive partition takes about 1.9 h and the positives about 19 h per seed; stop at the stage boundary after r_20261006 (dispatch RESUME4 section 5; RESUME2 item 10)" > $S/STOP_forecast
cat $S/STOP_forecast; echo "$(date -Ins) STOP_forecast written (median forecast over 24 h/seed); r_20261006 continues to its end; chain halts before v_20261006" >> $S/stages.log
ps -o pid,args -u thsxw --no-headers | grep cl308_gpu | grep -v -E "bwrap|grep" | cut -c1-120
echo === end
