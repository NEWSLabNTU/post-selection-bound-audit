#!/bin/bash
R=/tmp3/thsxw_wf/cl447_b142; M=$R/mnt_disk1; O=$R/runs/eq0001
bash $R/tools/run_role_142.sh $M /mnt/disk1/thsxw/cl447_wayformer_h5/runtime/train-s02-batch-0001/attempt-2/plan_write.json $O/write
if [ "$(cat $O/write/rc)" != "0" ]; then echo "WRITE_FAILED_STOP" > $O/state; exit 1; fi
date -Iseconds > $O/compare_start
echo "658849c6dc54c4b0fd39e8fccad2497a864d45d6845bf6d6afe12e6bff98746d  $R/tools/compare_products_v1.py" | sha256sum -c > $O/compare_sha_before || { echo "COMPARE_SHA_STOP" > $O/state; exit 1; }
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 ionice -c2 -n7 /home/thsxw/cl464/venv310/bin/python -B $R/tools/compare_products_v1.py /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2 $M/thsxw/cl447_wayformer_h5/h5/train-s02-batch-0001-wayformer-full-a2 $O/reference_BATCH_RECEIPT.json $O/compare_v1.json > $O/compare.stdout 2> $O/compare.stderr
c=$?
echo $c > $O/compare.rc
date -Iseconds > $O/compare_end
sha256sum $R/tools/compare_products_v1.py > $O/compare_sha_after
case $c in 0) echo IDENTICAL > $O/state;; 1) echo DIFFERENT_STOP > $O/state;; *) echo COMPARE_ERROR_STOP > $O/state;; esac
