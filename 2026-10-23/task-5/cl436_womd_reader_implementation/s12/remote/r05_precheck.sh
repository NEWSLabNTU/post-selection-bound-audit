# CL436 supplement 12, read-only, before deploying: the inputs the dev33 sequence will name.
R=/home/thsxw/cl436_womd_reader
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins
echo "== paths of dev32 inside the small cohort's configuration"
grep -o '"[^"]*dev_32[^"]*"' $R/t11/cohorts/smoke/config.json | LC_ALL=C sort | uniq -c
echo "== stored inputs"
for p in $R/harness_32/STANDIN_EVIDENCE.json $R/harness_29/rehearsal_real/REHEARSAL_EVIDENCE.json $R/t32/runs/large600/config.json $R/t32/boundary $R/dev_32/code.tar $R/dev_29/code.tar; do if test -e $p; then echo "present $p"; else echo "absent $p"; fi; done
echo "== real paths"
readlink -f $R
echo "== dev32 master"
tail -n 2 $R/t11.log
echo "== end"
