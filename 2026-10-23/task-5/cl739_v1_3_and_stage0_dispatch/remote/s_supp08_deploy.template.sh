nvidia-smi
# CL739 supplement 08: deploy v1.3 r4 and run the confirmation (synthetic gains, real object IDs).  Writes only new
# entries under R: code_r4(.tar), tools_r4, runs/s08_r4_G, runs/s08_r4_P, runs/kill_r4, run_r4.sh,
# inputs/driver_kill_r4.json, logs/*r4* / s08_* / cmp* / kill_r4.out / tests_supp08.log.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
for d in code_r4 code_r4.tar tools_r4 runs/s08_r4_G runs/s08_r4_P runs/kill_r4 run_r4.sh inputs/driver_kill_r4.json; do
  test -e $R/$d && { echo "STOP: $R/$d exists"; exit 3; }
done
[ "$(ps -eo comm | grep -c 'cuda-mp[s]')" = "0" ] || { echo "STOP: MPS daemon present"; exit 8; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' '); echo "avail_bytes=$AVAIL"
[ "$AVAIL" -ge 50000000000 ] || { echo "STOP: free space below the 50 GB margin"; exit 6; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA $1"; exit 4; }; }
chk $R/inputs/object_ids_cache.json 35bab3659f8071a60833bd5f23f24d320f1d9fdbd98150aa2a3a868e6362ceb2
mkdir -p $R/code_r4 $R/tools_r4
echo '__TAR__' | base64 -d > $R/code_r4.tar && chk $R/code_r4.tar __TAR_SHA__
( cd $R/code_r4 && tar -xf $R/code_r4.tar < /dev/null )
echo '__CMP5__' | base64 -d > $R/tools_r4/compare_r2_r3_outputs.py && chk $R/tools_r4/compare_r2_r3_outputs.py __CMP5_SHA__
echo '__CMP7__' | base64 -d > $R/tools_r4/compare_readings_r3_r4.py && chk $R/tools_r4/compare_readings_r3_r4.py __CMP7_SHA__
echo '__KILL__' | base64 -d > $R/tools_r4/kill_under_driver.py && chk $R/tools_r4/kill_under_driver.py __KILL_SHA__
echo '__RUN__' | base64 -d > $R/run_r4.sh && chk $R/run_r4.sh __RUN_SHA__
echo '__CFG__' | base64 -d > $R/inputs/driver_kill_r4.json && chk $R/inputs/driver_kill_r4.json __CFG_SHA__
nohup setsid sh $R/run_r4.sh < /dev/null > $R/logs/run_r4_wrapper.log 2>&1 &
echo $! > $R/run_r4.pid
sleep 20; cat $R/logs/run_r4.status; ps -o pid,stat,etime,args --ppid $(cat $R/run_r4.pid) | cut -c1-150
date -Iseconds
echo === end
