#!/usr/bin/env bash
# From T5: seed 07's later step from the landed manifest; check_z; packed digests.  PC only.
set -u -o pipefail
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020; O=$D/release_cl1058/s07_later; R=$D/records
python -I -B -X utf8 $D/code/cl1058/make_cl1058.py later $O 07 $D/p6_s07/MANIFEST.json waiter_s06_later | tr -d '\r' | tee $R/GEN_S07_LATER_console.txt || exit 1
python -I -B -X utf8 $D/code/cl1058_rehearsal/check_z.py $O $D/p6_s07/MANIFEST.json 07 $D/rehearsal_z_s07_landed 2>&1 | tr -d '\r' | tee $R/Z_S07_LANDED_console.txt
tail -1 $R/Z_S07_LANDED_console.txt | grep -q "RESULT PASS 11/11" || { echo "STOPPED check_z"; exit 1; }
S=$(ls $O/step*_241.sh); [ $(echo "$S" | wc -l) = 1 ] || { echo "STOPPED more than one script"; exit 1; }
python -I -B -X utf8 $D/code/cl1063/compare_packed.py later $S 2>&1 | tr -d '\r' | tee $R/COMPARE_PACKED_S07_LATER.txt
tail -1 $R/COMPARE_PACKED_S07_LATER.txt | grep -q "RESULT PASS" || { echo "STOPPED packed digests"; exit 1; }
{ sha256sum $O/*; date -Is; } | tee $R/PRE_RUN_SHA_S07_LATER.txt
cat $O/STEP*.json
echo GEN_DONE
