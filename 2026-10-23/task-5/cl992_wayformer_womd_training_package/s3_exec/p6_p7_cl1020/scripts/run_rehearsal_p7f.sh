# run_rehearsal_p7f.sh NN : digests first, then the rehearsal on 241 through the wrapper (run from T5)
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020
N=$1
python -I -B $D/code/p7f_rehearsal/make_rehearsal.py $N || exit 1
( cd $D && find code/p7f code/p7f_rehearsal -name '*.py' | sort | xargs sha256sum; sha256sum scripts/rehearse_p7f_$N.sh; date '+%F %T %z' ) > $D/records/PRE_RUN_SHA_P7F_$N.txt
tail -2 $D/records/PRE_RUN_SHA_P7F_$N.txt
python -I -B -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --timeout 3600 --script $D/scripts/rehearse_p7f_$N.sh > $D/records/REHEARSAL_P7F_${N}_console.txt 2>&1
sed -n '/REHEARSAL_RC/,$p' $D/records/REHEARSAL_P7F_${N}_console.txt | cut -c1-900 | grep -v "^RAN\|^CODE"
