set -u
O=/mnt/evo/thsxw/womd_train/cl268_trbias/open; L=$O/logs/v2
for i in $(seq 1 55); do
  test -f $L/inventory.done && break
  sleep 10
done
date -Iseconds
echo "roots done: $(grep -c '"inventory_root"' $L/inventory.stderr 2>/dev/null)"
tail -2 $L/inventory.stderr
test -f $L/inventory.done && { echo "rc $(cat $L/inventory.rc)"; cat $L/inventory.started $L/inventory.done; }
cat $L/run_stage1.log
