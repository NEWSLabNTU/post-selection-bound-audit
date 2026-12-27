# Read the rehearsal's own administrative records (synthetic stand-in folder on 118).
cd /home/thsxw/k11_k6sim/toff_rehearsal_01/ok/cl436_womd_reader/cl1329_arm_toff241
ls -la
for f in HOLD.json EXIT.json WORKER.json; do test -e "$f" && { echo "== $f"; cat "$f"; }; done
exit 0
