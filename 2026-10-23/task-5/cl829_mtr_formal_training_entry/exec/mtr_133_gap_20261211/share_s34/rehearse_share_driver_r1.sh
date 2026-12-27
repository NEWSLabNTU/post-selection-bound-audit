set -u
# CPU rehearsal on 133 in one installed folder with the synthetic stand-in model: noise_share_driver.sh + noise_share.py against the
# installed drivers of the same sets, output of the new one on the real NAS. usage: bash rehearse_share_driver_r1.sh PKG FOLDER SEED NAS_DIR
P=$1; D=$2; S=$3; N=$4; cd "$D" || exit 3; mkdir smoke_share || exit 3; ok=1; T=smoke_share; mkdir -p "$N"
echo '{"components": {"smoke": 1}}' > $T/RESERVE.json; printf 'seg_c0 0 8\nseg_c1 8 16\n' > $T/PLAN.txt; printf 'seg_c0\n' > $T/ALLOT.txt
sha() { sha256sum < "$1" | cut -d' ' -f1; }
CS=$(sha tools/CURVE_AMPS.txt); SS=$(sha tools/REG_SETS.txt); PL=$(sha $T/PLAN.txt)
new() { # log, set, segment, top folder
  NOISE_D=$D NOISE_HOST=133 CURVE_SEED=$S CURVE_AMP=$2 SHARE_SEG=$3 SHARE_OUT=$N/$2 SHARE_LEDGERS=$D/$T/ledgers/$2__$3 PLAN_SHA=$PL PLAN_FILE=$T/PLAN.txt CURVE_SHA=${CSX:-$CS} SETS_SHA=$SS DENSE_CHECK=0 NOISE_MODE=synthetic NOISE_TOP=$4 NAS_FLOOR=${FL:-1000000} \
    bash "$P/noise_share_driver.sh" > $T/$1.log 2>&1; }
old() { NOISE_D=$D NOISE_HOST=133 CURVE_SEED=$S CURVE_AMP=$2 NOISE_ALLOT=$T/ALLOT.txt PLAN_SHA=$PL PLAN_FILE=$T/PLAN.txt AMPS_SHA=$4 NAS_PARENT= NOISE_MODE=synthetic NOISE_TOP=$T bash tools/$3 > $T/$1.log 2>&1; }
say() { [ "$2" = 1 ] && echo "SCASE $1 PASS" || { echo "SCASE $1 FAIL"; ok=0; tail -n 6 $T/$1.log | cut -c1-300; }; }
waitf() { for i in $(seq 1 90); do [ -e "$1" ] && return 0; sleep 1; done; return 1; }
for x in "amp2_1p0m noise_curve_driver.sh $CS n1 n1b" "reg_n2_0p01m noise_reg_driver.sh $SS n2"; do set -- $x; a=$1; d=$2; h=$3; shift 3
  old old_$a $a $d $h; waitf $T/$a/seg_c0/SEG_VERIFIED.json; new same_$a $a seg_c0 $T; waitf $N/$a/seg_c0/SEG_VERIFIED.json; sleep 1
  r=0; runtime/bin/python -I -B "$P/compare_share_r1.py" $T/$a/seg_c0 $N/$a/seg_c0 "$@" >> $T/same_$a.log 2>&1 && grep -q '^SHARE_SAME' $T/same_$a.log && [ ! -e "$N/$a/writing_133/seg_c0" ] && grep -q '^SHARE_PLACED' $T/ledgers/${a}__seg_c0/finish.log \
    && grep -q '"segment": "seg_c0"' $N/$a/seg_c0/SEG_VERIFIED.json && r=1; say same_$a $r; grep '^SHARE_SAME' $T/same_$a.log; grep '^NOISE_END' $T/same_$a.log | cut -c1-520; done
new again amp2_1p0m seg_c0 $T; r=0; grep -q '^NOISE_DRIVER_REFUSED .* exists already' $T/again.log && r=1; say again $r
sed 's#tools/noise_share.py#'"$P"'/fault_share_r1.py#' "$P/noise_share_driver.sh" > $T/fault_driver.sh
( P0=$P; P=$D/$T/pf; mkdir $P; cp $T/fault_driver.sh $P/noise_share_driver.sh; new fault amp1_0p3m seg_c0 $T )
r=0; grep -q '^NOISE_SEGMENT_EXIT seg_c0 rc 5 ' $T/fault.log && grep -q '^NOISE_FILE_ERROR' $T/fault.log && [ ! -e $N/amp1_0p3m/seg_c0 ] && [ -d $N/amp1_0p3m/writing_133/seg_c0 ] && r=1; say fault $r; echo "lines kept after the fault: $(cat $T/ledgers/amp1_0p3m__seg_c0/*/LEDGER.jsonl 2>/dev/null | wc -l)"
old old_resume amp1_0p3m noise_curve_driver.sh $CS; waitf $T/amp1_0p3m/seg_c0/SEG_VERIFIED.json; new resume amp1_0p3m seg_c0 $T; waitf $N/amp1_0p3m/seg_c0/SEG_VERIFIED.json; sleep 1
r=0; grep -q '"resumed": true' $T/resume.log && runtime/bin/python -I -B "$P/compare_share_r1.py" $T/amp1_0p3m/seg_c0 $N/amp1_0p3m/seg_c0 n1 n1b >> $T/resume.log 2>&1 && r=1; say resume $r; grep '^NOISE_START' $T/resume.log | cut -c1-300
CSX=0000 new wrong_digest amp3_3p0m seg_c1 $T; r=0; grep -q '^NOISE_DRIVER_REFUSED set table digest differs' $T/wrong_digest.log && [ ! -e $N/amp3_3p0m ] && r=1; say wrong_digest $r
FL=999999999999999999 new nas_full amp3_3p0m seg_c1 $T; r=0; grep -q '^NOISE_DRIVER_SPACE_LOW nas_avail' $T/nas_full.log && [ ! -e $N/amp3_3p0m/writing_133/seg_c1 ] && r=1; say nas_full $r
mkdir $T/top_stop; touch $T/top_stop/STOP_NOW; new stop amp3_3p0m seg_c1 $T/top_stop; r=0; grep -q '^NOISE_DRIVER_STOP_FILE next' $T/stop.log && r=1; say stop $r
[ $ok = 1 ] && echo "SHARE_DRIVER_REHEARSAL_ALL_PASS $S" || echo "SHARE_DRIVER_REHEARSAL_FAIL $S"
