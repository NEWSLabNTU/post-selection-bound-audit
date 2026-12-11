nvidia-smi
# CL739 supplement 09: deploy v1.3 r5 and run the confirmation (synthetic gains, real object IDs).  Writes only new
# entries under R: code_r5(.tar), tools_r5, tmp_r5, runs/s09_r5_G, runs/s09_r5_P, run_r5.sh, run_r5.pid,
# logs/run_r5* / s09_r5_* / cmp05_s09_* / cmp07_s09_* / tests_supp09.log.  Launch as the real chain: nohup setsid ... &.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
for d in code_r5 code_r5.tar tools_r5 tmp_r5 runs/s09_r5_G runs/s09_r5_P run_r5.sh run_r5.pid logs/run_r5.status logs/tests_supp09.log; do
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
mkdir -p $R/code_r5 $R/tools_r5
echo '__TAR__' | base64 -d > $R/code_r5.tar && chk $R/code_r5.tar __TAR_SHA__
( cd $R/code_r5 && tar -xf $R/code_r5.tar < /dev/null )
echo '__CMP5__' | base64 -d > $R/tools_r5/compare_r2_r3_outputs.py && chk $R/tools_r5/compare_r2_r3_outputs.py __CMP5_SHA__
echo '__CMP7__' | base64 -d > $R/tools_r5/compare_readings_r3_r4.py && chk $R/tools_r5/compare_readings_r3_r4.py __CMP7_SHA__
echo '__RUN__' | base64 -d > $R/run_r5.sh && chk $R/run_r5.sh __RUN_SHA__
nohup setsid sh $R/run_r5.sh < /dev/null > $R/logs/run_r5_wrapper.log 2>&1 &
echo $! > $R/run_r5.pid
sleep 20; cat $R/logs/run_r5.status; ps -o pid,stat,etime,args --ppid $(cat $R/run_r5.pid) | cut -c1-150
date -Iseconds
echo === end
