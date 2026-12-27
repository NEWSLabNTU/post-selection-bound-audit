set -u
# CPU rehearsal in one installed folder with the synthetic stand-in model (no card): driver, noise_reg.py, verify_reg_seg.py,
# zero_reg.py. usage: bash rehearse_reg_driver_r1.sh FOLDER SEED HOST. Writes FOLDER/smoke_reg only.
D=$1; S=$2; H=$3; cd "$D" || exit 3; mkdir smoke_reg || exit 3; ok=1; T=smoke_reg
echo '{"components": {"smoke": 1}}' > $T/RESERVE.json; printf 'seg_c0 0 8\nseg_c1 8 16\n' > $T/PLAN.txt; printf 'seg_c0\nseg_c1\n' > $T/ALLOT.txt; printf 'seg_c0\n' > $T/ALLOT1.txt
sha() { sha256sum < "$1" | cut -d' ' -f1; }
go() { # name, set line, table file, table digest, allotment, top folder
  NOISE_D=$D NOISE_HOST=$H CURVE_SEED=$S CURVE_AMP=$2 NOISE_ALLOT=$5 PLAN_SHA=$(sha $T/PLAN.txt) PLAN_FILE=$T/PLAN.txt AMPS_FILE=$3 AMPS_SHA=$4 NAS_PARENT= NOISE_MODE=synthetic NOISE_TOP=$6 \
    bash tools/noise_reg_driver.sh > $T/$1.log 2>&1; }
say() { [ "$2" = 1 ] && echo "DCASE $1 PASS" || { echo "DCASE $1 FAIL"; ok=0; tail -n 6 $T/$1.log | cut -c1-300; }; }
waitv() { for i in $(seq 1 60); do [ "$(ls $T/$1/*/SEG_VERIFIED.json 2>/dev/null | wc -l)" = "$2" ] && break; sleep 1; done; }
A=tools/REG_SETS.txt; AD=$(sha $A)
go right reg_0p1m $A $AD $T/ALLOT.txt $T; waitv reg_0p1m 2
r=0; [ "$(grep -c '^NOISE_SEGMENT_EXIT .* rc 0 ' $T/right.log)" = 2 ] && [ "$(cat $T/reg_0p1m/*/SEG_VERIFIED.json | grep '"n1b"' | grep '"n2"' | grep -c '"amplitude_m": 0.1,')" = 2 ] && r=1; say right $r
go right_n2 reg_n2_0p01m $A $AD $T/ALLOT.txt $T; waitv reg_n2_0p01m 2
r=0; [ "$(grep -c '^NOISE_SEGMENT_EXIT .* rc 0 ' $T/right_n2.log)" = 2 ] && [ "$(cat $T/reg_n2_0p01m/*/SEG_VERIFIED.json | grep -v '"n1"' | grep '"n2"' | grep -c '"amplitude_m": 0.01,')" = 2 ] && r=1; say right_n2 $r
cat $T/reg_*/*/SEG_VERIFIED.json | cut -c1-360; grep -h '^NOISE_END' $T/right.log $T/right_n2.log | cut -c1-420
go again reg_0p1m $A $AD $T/ALLOT.txt $T; r=0; [ "$(grep -c '^NOISE_SEGMENT_ALREADY_VERIFIED' $T/again.log)" = 2 ] && ! grep -q '^NOISE_SEGMENT_START' $T/again.log && r=1; say again $r
bad() { # name, line name, table text: the program must refuse and leave no segment folder
  printf "$3" > $T/$1.txt; mkdir $T/top_$1; cp $T/RESERVE.json $T/top_$1/; go $1 $2 $T/$1.txt $(sha $T/$1.txt) $T/ALLOT1.txt $T/top_$1
  r=0; grep -q '^NOISE_REFUSED amplitude .* is not the registered one of set' $T/$1.log && grep -q '^NOISE_SEGMENT_EXIT seg_c0 rc 3' $T/$1.log && [ ! -e $T/top_$1/$2/seg_c0 ] && r=1; say $1 $r; grep -h '^NOISE_REFUSED' $T/$1.log; }
bad wrong_value reg_0p1m 'reg_0p1m 0p1m 0.3\n'
bad wrong_set reg_n2_0p01m 'reg_n2_0p01m 0p1m 0.01\n'
bad misread reg_n2_0p01m 'reg_n2_0p01m n2_0p01m 0.1\n'
go wrong_digest reg_0p1m $T/wrong_value.txt $AD $T/ALLOT1.txt $T/top_wrong_value; r=0; grep -q '^NOISE_DRIVER_REFUSED amplitude table digest differs' $T/wrong_digest.log && r=1; say wrong_digest $r
mkdir $T/relabel; cp -r $T/reg_0p1m/seg_c0/START_* $T/reg_0p1m/seg_c0/END_* $T/reg_0p1m/seg_c0/n2 $T/relabel/
runtime/bin/python -I -B tools/verify_reg_seg.py "$D" $T/relabel $S n2_0p01m 0.01 > $T/verify_other.log 2>&1; r=0; grep -q '^SEG_VERIFY_FAILED END receipt is for seed' $T/verify_other.log && r=1; say verify_other $r
sed -i 's/"set": *"0p1m"/"set": "n2_0p01m"/; s/"amplitude_m": *0.1\b/"amplitude_m": 0.01/' $T/relabel/END_*.json
runtime/bin/python -I -B tools/verify_reg_seg.py "$D" $T/relabel $S n2_0p01m 0.01 > $T/verify_shards.log 2>&1; r=0; grep -qE '^SEG_VERIFY_FAILED n2 shard .* records seed' $T/verify_shards.log && [ ! -e $T/relabel/SEG_VERIFIED.json ] && r=1; say verify_shards $r
mkdir $T/top_stop; cp $T/RESERVE.json $T/top_stop/; touch $T/top_stop/STOP_NOW; go stop reg_0p1m $A $AD $T/ALLOT1.txt $T/top_stop; r=0; grep -q '^NOISE_DRIVER_STOP_FILE next' $T/stop.log && [ ! -e $T/top_stop/reg_0p1m/seg_c0 ] && r=1; say stop $r
( export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools" CURVE_SEED=$S CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$S PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
  CUDA_VISIBLE_DEVICES= runtime/bin/python -Bu tools/zero_reg.py synthetic "$D" ZERO_N2_WINDOWS_32.json $T/zero_synth 3 > $T/zero.log 2>&1 )
r=0; grep -q '^ZERO_N2_COMPLETE .*"all_windows_bitwise_equal": false.*"controls_failed_as_required": true' $T/zero.log && grep -q '^ZERO_REG_CODE ' $T/zero.log && [ "$(grep -o '"zero_inputs_bitwise": *true' $T/zero_synth/ZERO_N2_RESULT.json | wc -l)" = 3 ] && r=1; say zero $r; grep '^ZERO_REG_CODE' $T/zero.log
[ $ok = 1 ] && echo "REG_DRIVER_REHEARSAL_ALL_PASS $S" || echo "REG_DRIVER_REHEARSAL_FAIL $S"
