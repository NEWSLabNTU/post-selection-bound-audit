set -u
# CPU rehearsal of the curve driver, program and segment check in one installed folder, with the synthetic stand-in model (no
# card). usage: bash rehearse_driver_r1.sh FOLDER SEED HOST. Writes FOLDER/smoke_curve only.
D=$1; S=$2; H=$3; cd "$D" || exit 3; mkdir smoke_curve || exit 3; ok=1; T=smoke_curve
echo '{"components": {"smoke": 1}}' > $T/RESERVE.json; printf 'seg_c0 0 8\nseg_c1 8 16\n' > $T/PLAN.txt; printf 'seg_c0\nseg_c1\n' > $T/ALLOT.txt; printf 'seg_c0\n' > $T/ALLOT1.txt
sha() { sha256sum < "$1" | cut -d' ' -f1; }
go() { # name, amplitude line, table file, table digest, allotment, top folder
  NOISE_D=$D NOISE_HOST=$H CURVE_SEED=$S CURVE_AMP=$2 NOISE_ALLOT=$5 PLAN_SHA=$(sha $T/PLAN.txt) PLAN_FILE=$T/PLAN.txt AMPS_FILE=$3 AMPS_SHA=$4 NAS_PARENT= NOISE_MODE=synthetic NOISE_TOP=$6 \
    bash tools/noise_curve_driver.sh > $T/$1.log 2>&1; }
say() { [ "$2" = 1 ] && echo "DCASE $1 PASS" || { echo "DCASE $1 FAIL"; ok=0; tail -n 6 $T/$1.log | cut -c1-300; }; }
A=tools/CURVE_AMPS.txt; AD=$(sha $A)
go right amp2_1p0m $A $AD $T/ALLOT.txt $T; for i in $(seq 1 60); do [ "$(ls $T/amp2_1p0m/*/SEG_VERIFIED.json 2>/dev/null | wc -l)" = 2 ] && break; sleep 1; done
r=0; [ "$(grep -c '^NOISE_SEGMENT_EXIT .* rc 0 ' $T/right.log)" = 2 ] && [ "$(cat $T/amp2_1p0m/*/SEG_VERIFIED.json | grep -c '"amplitude_m": 1.0')" = 2 ] && r=1; say right $r
cat $T/amp2_1p0m/*/SEG_VERIFIED.json | cut -c1-330; grep -h '^NOISE_END' $T/right.log | cut -c1-330
bad() { # name, table text: the program must refuse and leave no segment folder
  printf "$2" > $T/$1.txt; mkdir $T/top_$1; cp $T/RESERVE.json $T/top_$1/; go $1 amp1_0p3m $T/$1.txt $(sha $T/$1.txt) $T/ALLOT1.txt $T/top_$1
  r=0; grep -q '^NOISE_REFUSED amplitude .* is not a registered curve amplitude' $T/$1.log && grep -q '^NOISE_SEGMENT_EXIT seg_c0 rc 3' $T/$1.log && [ ! -e $T/top_$1/amp1_0p3m/seg_c0 ] && r=1; say $1 $r; grep -h '^NOISE_REFUSED' $T/$1.log; }
bad wrong_value 'amp1_0p3m 1 0.5\n'
bad wrong_index 'amp1_0p3m 1 1.0\n'
bad small_amplitude 'amp1_0p3m 0 0.1\n'
go wrong_digest amp1_0p3m $T/wrong_value.txt $AD $T/ALLOT1.txt $T; r=0; grep -q '^NOISE_DRIVER_REFUSED amplitude table digest differs' $T/wrong_digest.log && [ ! -e $T/amp1_0p3m ] && r=1; say wrong_digest $r
mkdir $T/relabel; cp -r $T/amp2_1p0m/seg_c0/START_* $T/amp2_1p0m/seg_c0/END_* $T/amp2_1p0m/seg_c0/n1 $T/amp2_1p0m/seg_c0/n1b $T/relabel/
runtime/bin/python -I -B tools/verify_curve_seg.py "$D" $T/relabel $S 3 3.0 > $T/verify_other.log 2>&1; r=0; grep -q '^SEG_VERIFY_FAILED END receipt is for seed' $T/verify_other.log && r=1; say verify_other $r
sed -i 's/"amp_idx": *2/"amp_idx": 3/; s/"amplitude_m": *1.0/"amplitude_m": 3.0/' $T/relabel/END_*.json
runtime/bin/python -I -B tools/verify_curve_seg.py "$D" $T/relabel $S 3 3.0 > $T/verify_shards.log 2>&1; r=0; grep -qE '^SEG_VERIFY_FAILED n1 shard .* records seed' $T/verify_shards.log && [ ! -e $T/relabel/SEG_VERIFIED.json ] && r=1; say verify_shards $r
touch $T/STOP_NOW; go stop amp3_3p0m $A $AD $T/ALLOT1.txt $T; r=0; grep -q '^NOISE_DRIVER_STOP_FILE next' $T/stop.log && [ ! -e $T/amp3_3p0m/seg_c0 ] && r=1; say stop $r
[ $ok = 1 ] && echo "DRIVER_REHEARSAL_ALL_PASS $S" || echo "DRIVER_REHEARSAL_FAIL $S"
