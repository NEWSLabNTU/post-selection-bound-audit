nvidia-smi
# CL739 supplement 09: second 241 run of v1.3 r5 (after the P33 code fix and check fix 1), deploy and run the confirmation (synthetic gains, real object IDs).  Writes only new
# entries under R: code_r5b(.tar), tools_r5b, tmp_r5b, runs/s09_r5b_G, runs/s09_r5b_P, run_r5b.sh, run_r5b.pid,
# logs/run_r5* / s09_r5b_* / cmp05_s09_* / cmp07_s09_* / tests_supp09b.log.  Launch as the real chain: nohup setsid ... &.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
for d in code_r5b code_r5b.tar tools_r5b tmp_r5b runs/s09_r5b_G runs/s09_r5b_P run_r5b.sh run_r5b.pid logs/run_r5b.status logs/tests_supp09b.log; do
  test -e $R/$d && { echo "STOP: $R/$d exists"; exit 3; }
done
for d in code_r2 code_r4 runs/s07_r2_P runs/s07_r2_G runs/s08_r4_P/supp07_readings.json runs/s08_r4_G/supp07_readings.json; do
  test -e $R/$d || { echo "STOP: $R/$d missing"; exit 7; }
done
[ "$(ps -eo comm | grep -c 'cuda-mp[s]')" = "0" ] || { echo "STOP: MPS daemon present"; exit 8; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' '); echo "avail_bytes=$AVAIL"
[ "$AVAIL" -ge 50000000000 ] || { echo "STOP: free space below the 50 GB margin"; exit 6; }
echo "r4 test processes still present: $(ps -eo pid,args | grep -cE 'tests.test_cl739_supp08_r[2]|run_r4.s[h]')"
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA $1"; exit 4; }; }
chk $R/inputs/object_ids_cache.json 35bab3659f8071a60833bd5f23f24d320f1d9fdbd98150aa2a3a868e6362ceb2
mkdir -p $R/code_r5b $R/tools_r5b
echo '__TAR__' | base64 -d > $R/code_r5b.tar && chk $R/code_r5b.tar __TAR_SHA__
( cd $R/code_r5b && tar -xf $R/code_r5b.tar < /dev/null )
echo '__CMP5__' | base64 -d > $R/tools_r5b/compare_r2_r3_outputs.py && chk $R/tools_r5b/compare_r2_r3_outputs.py __CMP5_SHA__
echo '__CMP7__' | base64 -d > $R/tools_r5b/compare_readings_r3_r4.py && chk $R/tools_r5b/compare_readings_r3_r4.py __CMP7_SHA__
echo '__RUN__' | base64 -d > $R/run_r5b.sh && chk $R/run_r5b.sh __RUN_SHA__
nohup setsid sh $R/run_r5b.sh < /dev/null > $R/logs/run_r5b_wrapper.log 2>&1 &
echo $! > $R/run_r5b.pid
sleep 20; cat $R/logs/run_r5b.status; ps -o pid,stat,etime,args --ppid $(cat $R/run_r5b.pid) | cut -c1-150
date -Iseconds
echo === end
