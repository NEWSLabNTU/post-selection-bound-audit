nvidia-smi
# CL739 supplement 11: final package; deploy and run the confirmation (synthetic gains, real object IDs).  Writes only new
# entries under R: code_final(.tar), tools_final, tmp_final, runs/s11_final_G, runs/s11_final_P, run_final.sh, run_final.pid,
# logs/run_final* / s11_final_* / cmp05_s11_* / cmp07_s11_* / tests_supp11.log.  Launch as the real chain: nohup setsid ... &.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
for d in code_final code_final.tar tools_final tmp_final runs/s11_final_G runs/s11_final_P run_final.sh run_final.pid logs/run_final.status logs/tests_supp11.log; do
  test -e $R/$d && { echo "STOP: $R/$d exists"; exit 3; }
done
for d in code_r2 code_r4 runs/s07_r2_P runs/s07_r2_G runs/s09_r5b_P/supp07_readings.json runs/s09_r5b_G/supp07_readings.json code_r5b; do
  test -e $R/$d || { echo "STOP: $R/$d missing"; exit 7; }
done
[ "$(ps -eo comm | grep -c 'cuda-mp[s]')" = "0" ] || { echo "STOP: MPS daemon present"; exit 8; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' '); echo "avail_bytes=$AVAIL"
[ "$AVAIL" -ge 50000000000 ] || { echo "STOP: free space below the 50 GB margin"; exit 6; }
echo "r4 test processes still present: $(ps -eo pid,args | grep -cE 'tests.test_cl739_supp08_r[2]|run_r4.s[h]')"
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA $1"; exit 4; }; }
chk $R/inputs/object_ids_cache.json 35bab3659f8071a60833bd5f23f24d320f1d9fdbd98150aa2a3a868e6362ceb2
mkdir -p $R/code_final $R/tools_final
echo '__TAR__' | base64 -d > $R/code_final.tar && chk $R/code_final.tar __TAR_SHA__
( cd $R/code_final && tar -xf $R/code_final.tar < /dev/null )
echo '__CMP5__' | base64 -d > $R/tools_final/compare_r2_r3_outputs.py && chk $R/tools_final/compare_r2_r3_outputs.py __CMP5_SHA__
echo '__CMP7__' | base64 -d > $R/tools_final/compare_readings_r3_r4.py && chk $R/tools_final/compare_readings_r3_r4.py __CMP7_SHA__
echo '__P34__' | base64 -d > $R/tools_final/test_cl739_supp11_p34.py && chk $R/tools_final/test_cl739_supp11_p34.py __P34_SHA__
echo '__RUN__' | base64 -d > $R/run_final.sh && chk $R/run_final.sh __RUN_SHA__
nohup setsid sh $R/run_final.sh < /dev/null > $R/logs/run_final_wrapper.log 2>&1 &
echo $! > $R/run_final.pid
sleep 20; cat $R/logs/run_final.status; ps -o pid,stat,etime,args --ppid $(cat $R/run_final.pid) | cut -c1-150
date -Iseconds
echo === end
