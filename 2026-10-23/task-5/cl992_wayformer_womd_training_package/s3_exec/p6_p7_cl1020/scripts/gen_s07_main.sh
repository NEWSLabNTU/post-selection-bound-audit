#!/usr/bin/env bash
# From T5, after P6 of seed 07 landed: generate the three steps, M-6 check, packed digests.  PC only, nothing is sent.
set -u -o pipefail
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020; O=$D/release_cl1058/s07_main_first; R=$D/records
grep -q P6_S07_DONE $R/P6_S07_RUN_console.txt || { echo "STOPPED P6 not landed"; exit 1; }
python -I -B -X utf8 $D/code/cl1038/make_main_first.py seed $O 07 $D/p6_s07/MANIFEST.json | tr -d '\r' | tee $R/GEN_S07_MAIN_console.txt || exit 1
python -I -B -X utf8 $D/code/cl1038_rehearsal/check_m6.py $O $D/p6_s07/MANIFEST.json 07 $D/rehearsal_m6_s07_landed 2>&1 | tr -d '\r' | tee $R/M6_S07_LANDED_console.txt
tail -1 $R/M6_S07_LANDED_console.txt | grep -q "RESULT PASS" || { echo "STOPPED check_m6"; exit 1; }
python -I -B -X utf8 $D/code/cl1063/compare_packed.py main $O/step_2_start_241.sh $O/step_1_pause_241.sh $O/step_3_resume_241.sh 2>&1 | tr -d '\r' | tee $R/COMPARE_PACKED_S07_MAIN.txt
tail -1 $R/COMPARE_PACKED_S07_MAIN.txt | grep -q "RESULT PASS" || { echo "STOPPED packed digests"; exit 1; }
{ sha256sum $O/*; date -Is; } | tee $R/PRE_RUN_SHA_S07_MAIN.txt
echo GEN_DONE
