nvidia-smi
# CL739 supplement 07: deploy v1.3 r3 and start the rehearsal (real object IDs, synthetic gains).  Writes only new
# entries under R: code_r3(.tar), tools_r3, labels/syn_persist, labels/syn_cF, runs/chain_r3, runs/s07_*, run_r3.sh,
# inputs/driver_rehearsal_r3.json, logs/*r3* / s07_* / table_* / tests_supp07.log.
date -Iseconds; uptime; free -g | head -2
R=/home/thsxw/cl131/planted_signal_cl739
for d in code_r3 code_r3.tar tools_r3 labels/syn_persist labels/syn_cF runs/chain_r3 runs/s07_r2_G run_r3.sh inputs/driver_rehearsal_r3.json; do
  test -e $R/$d && { echo "STOP: $R/$d exists"; exit 3; }
done
[ "$(ps -eo comm | grep -c 'cuda-mp[s]')" = "0" ] || { echo "STOP: MPS daemon present"; exit 8; }
AVAIL=$(df -B1 --output=avail /home/thsxw/cl131 | tail -1 | tr -d ' '); echo "avail_bytes=$AVAIL"
[ "$AVAIL" -ge 50000000000 ] || { echo "STOP: free space below the 50 GB margin"; exit 6; }
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA $1"; exit 4; }; }
chk $R/inputs/object_ids_cache.json 35bab3659f8071a60833bd5f23f24d320f1d9fdbd98150aa2a3a868e6362ceb2
chk $R/inputs/PUSH63_DONE.md d2efe6e5a7087a034636d54ad540877dfe372252de13fd432be4c1554463a2bd
mkdir -p $R/code_r3 $R/tools_r3
echo '__TAR__' | base64 -d > $R/code_r3.tar && chk $R/code_r3.tar __TAR_SHA__
( cd $R/code_r3 && tar -xf $R/code_r3.tar < /dev/null )
chk $R/code_r3/inputs/FEASIBILITY_RECORD_MACHINE.md 5edaea1e2f6d9986d04e4fdba5b53221ffa41a23168bcd09a9e5c38a577fb5c9
echo '__MAKE__' | base64 -d > $R/tools_r3/make_supp07_tables.py && chk $R/tools_r3/make_supp07_tables.py __MAKE_SHA__
echo '__RUN__' | base64 -d > $R/run_r3.sh && chk $R/run_r3.sh __RUN_SHA__
echo '__CFG__' | base64 -d > $R/inputs/driver_rehearsal_r3.json && chk $R/inputs/driver_rehearsal_r3.json __CFG_SHA__
nohup setsid sh $R/run_r3.sh < /dev/null > $R/logs/run_r3_wrapper.log 2>&1 &
echo $! > $R/run_r3.pid
sleep 30; cat $R/logs/run_r3.status; ps -o pid,stat,etime,args --ppid $(cat $R/run_r3.pid) | cut -c1-150
date -Iseconds
echo === end
