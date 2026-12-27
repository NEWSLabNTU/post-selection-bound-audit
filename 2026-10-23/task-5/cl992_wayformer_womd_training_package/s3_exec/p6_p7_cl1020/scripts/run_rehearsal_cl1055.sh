# run_rehearsal_cl1055.sh NN MODE : digests first, then the rehearsal on 241 through the wrapper (run from T5)
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020
N=$1
python -I -B $D/code/cl1055_rehearsal/make_rehearsal_cl1055.py $N $2 || exit 1
( cd $D && sha256sum ACCEPTANCE_PLAN_CL1055.md; find code/cl1055 code/cl1055_rehearsal code/cl1038 code/cl1038_rehearsal code/handover -type f | sort | xargs sha256sum; sha256sum scripts/rehearse_cl1055_$N.sh; date '+%F %T %z' ) > $D/records/PRE_RUN_SHA_CL1055_$N.txt
tail -2 $D/records/PRE_RUN_SHA_CL1055_$N.txt
python -I -B -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --timeout 3600 --script $D/scripts/rehearse_cl1055_$N.sh > $D/records/REHEARSAL_CL1055_${N}_console.txt 2>&1 < /dev/null
cut -c1-420 $D/records/REHEARSAL_CL1055_${N}_console.txt | tail -90
