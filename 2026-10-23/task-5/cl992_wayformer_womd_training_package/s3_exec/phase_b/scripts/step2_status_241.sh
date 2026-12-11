set -u
# CL992-S3 phase B step 2 (241): read-only status of the detached runner.  Writes nothing, signals nothing.
# Prints the runner log, STEP2_DONE.json if present, P1_RESULT.json, every receipt under receipts/ (all are this task's
# own check outputs), the manifest's line count and digest, the reconversion receipt and guard events, and df.
export LC_ALL=C
S3=/mnt/evo/thsxw/womd_train/cl992_s3
echo "CLOCK $(date '+%F %T %z')"
echo "== runner process"; ps -o pid,etimes,args -p 406176 || echo "runner 406176 not running"
echo "== runner.log"; cat $S3/logs/runner.log
echo "== runner.out"; cat $S3/logs/runner.out
echo "== STEP2_DONE.json"; cat $S3/STEP2_DONE.json 2>&1
echo "== P1_RESULT.json"; cat $S3/p1/P1_RESULT.json 2>&1
for f in $S3/receipts/*.txt; do echo "== receipt $(basename $f) sha256 $(sha256sum $f | cut -c1-64)"; cat $f; done
echo "== manifest"; wc -l $S3/manifests/converted_v2.sha256 2>&1; sha256sum $S3/manifests/converted_v2.sha256 2>&1
echo "== meta lists"; wc -l $S3/meta/*.txt 2>&1; sha256sum $S3/meta/*.txt 2>&1
echo "== reconversion"; cat $S3/reconvert_logs/00008/receipt.json 2>&1; cat $S3/reconvert_logs/00008/conversion_guard.json 2>&1; echo
ls $S3/reconvert/00008 2>/dev/null | wc -l
echo "== df"; df -B1 /mnt/evo
echo "CLOCK_END $(date '+%F %T %z')"
