# run_rehearsal_p5x.sh NN : digests first, then the rehearsal on 241 through the wrapper (run from T5)
D=cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020
N=$1
cp -n $D/code/p7/ref_xy30.py $D/code/p7s2/ref_xy30.py
cp -rn $D/code/p5x/wfledger $D/code/p7s2/
python -I -B $D/code/p5x_rehearsal/make_rehearsal.py $N || exit 1
( cd $D && sha256sum code/p5x/*.py code/p5x/wfledger/*.py code/p7s2/*.py code/p7s2/wfledger/*.py code/p5x_rehearsal/*.py scripts/rehearse_p5x_$N.sh; date '+%F %T %z' ) > $D/records/PRE_RUN_SHA_P5X_$N.txt
tail -2 $D/records/PRE_RUN_SHA_P5X_$N.txt
python -I -B -X utf8 cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --timeout 560 --script $D/scripts/rehearse_p5x_$N.sh > $D/records/REHEARSAL_P5X_${N}_console.txt 2>&1
sed -n '/REHEARSAL_RC/,$p' $D/records/REHEARSAL_P5X_${N}_console.txt | cut -c1-700 | tail -70
