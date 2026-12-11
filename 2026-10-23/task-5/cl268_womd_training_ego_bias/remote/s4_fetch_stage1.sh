set -u
O=/mnt/evo/thsxw/womd_train/cl268_trbias/open; L=$O/logs/v2; V=/home/thsxw/cl131/cl268_trbias/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Iseconds
echo "=== whitelist check of inventory and test-run logs"
cd $V/code && CL268_TEST_ROOT=$O/dryrun/v2 PYTHONDONTWRITEBYTECODE=1 $PY -B - <<'PY'
import sys
sys.argv = ['x']
import test_cl268 as T
L = '/mnt/evo/thsxw/womd_train/cl268_trbias/open/logs/v2/'
lines = open(L + 'inventory.stderr').read().splitlines()
print('inventory.stderr lines', len(lines), 'non-whitelisted', sum(not T.line_ok(x) for x in lines))
print('inventory.stdout bytes', len(open(L + 'inventory.stdout').read()))
PY
echo "=== files"
sha256sum $O/inventory/INVENTORY.json $O/dryrun/v2/DRYRUN_SUMMARY.json $L/tests.stderr $L/inventory.stderr
ls $O/inventory | wc -l
du -sb $O/inventory $O/dryrun/v2
echo "=== INVENTORY.json"; cat $O/inventory/INVENTORY.json
echo "=== DRYRUN_SUMMARY.json"; cat $O/dryrun/v2/DRYRUN_SUMMARY.json
echo "=== tests.stderr"; cat $L/tests.stderr
df -B1 /mnt/evo | tail -1
