# run_rehearsal_cl1064.sh NN MODE : digests first, then the rehearsal on 241 through the wrapper (run from T5)
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020
N=$1
python -I -B $D/code/cl1064_rehearsal/make_rehearsal_cl1064.py $N $2 || exit 1
( cd $D && sha256sum ACCEPTANCE_PLAN_CL1064.md; find code/cl1064 code/cl1064_rehearsal code/cl1055 code/cl1058 code/cl1038 code/cl1038_rehearsal code/handover -type f | sort | xargs sha256sum; sha256sum scripts/rehearse_cl1064_$N.sh; date '+%F %T %z' ) > $D/records/PRE_RUN_SHA_CL1064_$N.txt
tail -2 $D/records/PRE_RUN_SHA_CL1064_$N.txt
python -I -B -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --timeout 3600 --script $D/scripts/rehearse_cl1064_$N.sh > $D/records/REHEARSAL_CL1064_${N}_console.txt 2>&1 < /dev/null
tr -d '\r' < $D/records/REHEARSAL_CL1064_${N}_console.txt | cut -c1-420 | tail -90
