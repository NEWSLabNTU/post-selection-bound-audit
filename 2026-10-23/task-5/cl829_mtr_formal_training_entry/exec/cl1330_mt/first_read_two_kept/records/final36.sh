# Every test of the second version, on made-up data, PC only. Usage: final36.sh (as final35.sh) <stream>; streams may run side by side, five at a time. Outputs in records/final36
S="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224/w"; R="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept"
D="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224"; P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; O="$R/records/final36"; V="$S/run41/v2"; X="$V/varied_ppp/parts.json"; T="$D/final36"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
[ -n "$FRESH" ] && T="$D/final36_$FRESH"; C="$S/final36_c$FRESH"; mkdir -p "$O" "$T" "$C"      # FRESH=<name>: another scratch folder
one() { out="$O/$1.txt"; shift; timeout 400 "$P" -B -s -X utf8 "$@" > "$out" 2>&1; rc=$?; echo "$(basename "$out") exit $rc | $(tail -n 1 "$out" | cut -c1-120) | $(date +%H:%M:%S)"; }
run() { for k in "$@"; do one "run41_$k" "$R/rehearsal/run41.py" "$V" "$k"; done; }
state() { for k in "$@"; do one "state25_$k" "$R/records/state25.py" "$R" "$X" "$V" "$k"; done; }
case $1 in
a1) one unit25 "$R/records/unit25.py" "$R/code" "$T/unit25"; one ids17 "$R/records/stand_in17.py" "$R/code" - - ids; one split21 "$R/records/split21.py" "$R" "$T/split";;
a2) one whole18 "$R/records/whole18.py" "$R/code" "$T/whole"
    one gate17_1e-13 "$R/records/stand_in17.py" "$R/code" "$X" "$C/g13" gate 1e-13 refused; one gate17_1e-8 "$R/records/stand_in17.py" "$R/code" "$X" "$C/g8" gate 1e-8 accepted;;
a3) mkdir -p "$T/store" "$C/release"; one test_store "$R/records/A_store_release/test_store49.py" "$T/store"; one test_release "$R/records/A_store_release/test_release.py" "$C/release" "$S/tq/parts_wrapped.json"
    one test_ledger "$R/records/ledger41/check_ledger41.py" "$T/ledger";;
a4) for k in stale_state no_product gap; do one "state18_$k" "$R/records/state18.py" "$R" "$X" "$V" $k; done;;
b1) run plain no_C;;  b2) run spent numbers;;  b3) run C_again C_moved;;  c1) run by_itself person F_moved;;  c2) run review expires;;  d) run judged archive;;
e1) run lasting;;  e3) run F_again let_again;;  e2) run refuse let_once; one run41_gen60_parents "$R/rehearsal/run41.py" "$S/run41/gen60" parents;;
f1) state c_pass all_there;;  f2) state product sealed;;  i) state damaged journal gone;;  j) state noroot back noC;;  k) state noF statekey digit;;  l) state logline stages mount;;
g) state memory spare changed;;
g2) state all_there;;
m0) one programs "$R/rehearsal/programs41.py" "$R";;
p) one small27 "$R/records/small27.py" "$R" "$X" "$V"; one test_watch41 "$R/watch/test_watch41.py" "$V" "$T/watch";;
m) for k in $2; do one "state26_$k" "$R/records/state26.py" "$R" "$X" "$V" $k; done;;
n1) one labels_try42 "$R/rehearsal/labels_try42.py" "$T/labels"; one real_free42 "$R/records/real_free42.py" "$R" "$V/varied_ppp" "$C/real_free";;
n2) one free41_pass "$R/rehearsal/free41.py" "$C/free_pass" "$V/varied_ppp" one pass; one free41_stop "$R/rehearsal/free41.py" "$C/free_stop" "$V/varied_ppp" one asks opens refuse;;
o1) one dress49_scenes "$R/rehearsal/dress49.py" "$T/dress" 60 scenes; one dress49_set "$R/rehearsal/dress49.py" "$T/dress" 60 set 4
    one dress49_converted "$R/rehearsal/dress49.py" "$T/dress" 60 read converted;;
o2) one dress49_tables "$R/rehearsal/dress49.py" "$T/dress" 60 read tables; one dress49_same "$R/rehearsal/dress49.py" "$T/dress" 60 same;;      # after o1
h) one direct41 "$R/rehearsal/direct41.py" "$V/varied_ppp" "$2" "$C/direct_$$"; one decision_try49 "$R/rehearsal/decision_try49.py" "$V/varied_ppp" "$2" "$V/plain_13/root" "$C/decision_$$";;      # $2 = the root of run41 plain, b1
esac
true
# what the change of 2026-12-24 brought, against plain_03, the program before it; and the change of 2026-12-25 by kept_try52, with_without50
[ "$1" = q ] && one donor_try50 "$R/rehearsal/donor_try50.py" "$V/varied_ppp" "$2" "$V/plain_03/root" "$C/donor_$$"
[ "$1" = r ] && one kept_try52 "$R/rehearsal/kept_try52.py" "$V/varied_ppp" "$2" "$C/kept_$$"
[ "$1" = s ] && run beside beside_C beside_dies beside_gone beside_again
if [ "$1" = u ]; then shift; one with_without50 "$R/rehearsal/with_without50.py" "$V" "$V" "$@"; one with_without50_itself "$R/rehearsal/with_without50.py" "$V" "$V" "${1%%=*}"; fi      # the second must fail
if [ "$1" = v ]; then one with_without50_spoiled "$R/rehearsal/with_without50.py" --spoiled --but 20261007:F_gain,20261008:F_gain,20261008:F_pick "$V" "$V" "$2"; fi
true
