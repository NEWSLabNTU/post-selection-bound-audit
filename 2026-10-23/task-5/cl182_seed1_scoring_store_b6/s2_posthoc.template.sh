nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
nproc; free -g | head -2; uptime
date -Iseconds
# CL182 §2 + §2b (CPU only, nice 19). Stage order: unit tests -> wrapper tests (addendum 7 item 4: replay seed 2 and seed 3
# from the existing CL169 stores, byte compare with CL155/CL158/CL169 deliveries; wrong target -> non-zero exit) ->
# seed-1 truth read once (store_s1.npz) -> store check vs actions.csv / ledger -> wait for desc -> seed-1 CL155 / CL158, readings A and B.
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007; L3=/home/thsxw/cl131/formal_s20261008/ledger; L1=/home/thsxw/cl131/formal_s20261006/ledger
D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133
S151=/home/thsxw/cl131/cl151_scoring; S152=/home/thsxw/cl131/cl152_desc; O155=/home/thsxw/cl131/cl155_posthoc; O158=/home/thsxw/cl131/cl158_posthoc2
W3=/home/thsxw/cl131/formal_s20261008/cl167; N3=/home/thsxw/cl131/cl169_posthoc_s3
W1=/home/thsxw/cl131/formal_s20261006/cl182; N=$W1/posthoc
REG1=/home/thsxw/cl131/formal_s20261006/gate/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md
test -d $W1 || { echo "STOP: $W1 missing"; exit 3; }
test -e $N && { echo "STOP: $N exists"; exit 3; }
mkdir -p $N && cd $N && echo '__B169__' | base64 -d > deploy_cl169.tar && tar -xf deploy_cl169.tar < /dev/null && echo '__BCHK__' | base64 -d > cl182_store_check.py
chk() { got=$(nice -n 19 sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_cl169.tar fefc02231f58bb05f0eea937143c427b631094037d1cc934563c4acfec57400d
chk cl155_posthoc.py 4ae24d7d31d4bcfb439c609bb118b48a79329ebad95acb7bfdeb146875495640
chk cl158_posthoc2.py 596cd7dff958da4f83b49276ec65457ef224d81f4df35d40d7849fc6f0388f7e
chk cl169_store.py cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959
chk cl169_wrap155.py 6fcc94cfc2de1d2b665d931ca730577cb71c425d1d5dd8829d174ec36a6e4a14
chk cl169_wrap158.py ec35068a9a60d5847aa1f7a554edc63e69ba6790a1c004d70cb96eaca994fd15
chk cl169_checks.py 646f528f8b52d0fc2a01bc7acc00197744760f0db410ac8c7649cb8e9fffbea7
chk tests/test_cl155_posthoc.py 6bf277dbc9c91df87f5bbd800a319e7555acf0b0bda9a8582abc7c3c6b7295dc
chk tests/test_cl158_posthoc2.py 8dccec652723abc6c14148eb276abe0a9e0f87ff408f194d671523d1b6b1e0d1
chk tests/test_cl169_replay.py 79ed0e0367fd5ed31e7715ef95d2e366c887744a16a27d3aeae9c416ec48095d
chk cl182_store_check.py __CHKSHA__
echo "== seed 2 / seed 3 replay inputs (read-only)"
chk $C2/ledger/HEADER.json 26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e
chk $L3/HEADER.json 9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42
chk $C2/cache_v2/HEADER.json b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
chk $N3/store/store_s2.npz b229a8cd8ad3cf33bc39eef3a9ed88bee753c98b1adb090323409de367822a65
chk $N3/store/store_s3.npz 75d2963f483e697546784f0fb4e7f5b0d93caaa5c61625fd6dc9cb00030ecde0
chk $N3/unlock_s2.json b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653
chk $N3/unlock_s3.json 861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510
chk $S151/out/windows.csv 01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe
chk $S151/out/actions.csv c7aebaa936e33dbaf972a3464220352baceb02d7ecba6b30000a2729304c67be
chk $S151/out/SUMMARY.json 2b388be6e84d961c38f7e260d25c67c8d362ccb0141ccb1a2206f3132b9130f2
chk $S152/out/window_quantities.csv bb77c1e11aaa24c514e015a7764952a44e0eaa15c2c2b83b33b2f71d7a55c767
chk $S152/out/BANDS.json 434a29d66dbeca9781ba9d17376fabc25add9af6dcb15e026cbbbe8e0cfdc0c5
chk $S152/out/T2_B2.csv 4c3d96c354419cffbc4b7a37e913fd2f67228943d20457fb4e2cc6ca96535994
chk $S152/out/T3_B4.csv 5d5bcdf5faf19253992dc5eb08a00feb73c00d2e180d251db59e8f5c00e47649
chk $O155/out/T4_A4_cross_metric.csv 10089f6cf4ebacc63cf8d97d193aba32c01df1a2c17afffc89c33d1aee04df7f
chk $W3/scoring/out/windows.csv 7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736
chk $W3/scoring/out/actions.csv 1852e47580318d25d4886879ba3924db2561a88bc8cee4760cde2357ef559884
chk $W3/scoring/out/SUMMARY.json ec5bb26fb5f44e93157b84e72d2d8fa89fe5fa491e94e1a6d5418ba461801ad0
chk $W3/desc/out/window_quantities.csv 31e802aaee06d38600833bd7301904e0680eb16cff7d87a9fff637a99089127d
chk $W3/desc/out/BANDS.json 1d524b307217c1b87cdf7df1ac0762509d0759ab8fbc8e1517e5aa74a2d867fd
chk $W3/desc/out/T2_B2.csv ff8b9a16f6c7965b8aa06b4dcfdf59398e7a0d2215c0828889c259b3e85fe75a
chk $W3/desc/out/T3_B4.csv 4794805efe76597fcdf88daf43bfa61e0cdb6c967de7b41f848e00382e6a7615
echo "== seed 1 inputs"
chk $L1/HEADER.json 7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491
chk $REG1 9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd
chk $W1/unlock_scoring.json a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0
chk $W1/scoring/out/windows.csv e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a
chk $W1/scoring/out/actions.csv 016a2ac9f047c4ee7d262be0efc5e580a1966e190dd26b316568920e1cc5214a
chk $W1/scoring/out/SUMMARY.json 62b055496e8766140839d9207e2c2c1b4c50f8d159bdcdcc07a268931fc8057b
chk $D/h5_b1/0.h5 ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa
for S in $S151/cl100_f3_scorer $W3/cl100_f3_scorer $W1/cl100_f3_scorer; do
  chk $S/ego_scorer.py 2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5
  chk $S/reference_predictors.py c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb
done
T=$(env PYTHONPATH=$C2/code $PY -B -c "from cl131.common import tools_sha256;print(tools_sha256())" < /dev/null); echo "tools_sha256=$T"
[ "$T" = 914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26 ] || { echo "STOP: tools"; exit 4; }
mkdir -p $N/tmp $N/store $N/t1 $N/t1s3 $N/t2 $N/s1
SC2=$S151/cl100_f3_scorer; SC3=$W3/cl100_f3_scorer; SC1=$W1/cl100_f3_scorer
R155="$PY -B $N/cl169_wrap155.py --script $N/cl155_posthoc.py"
R158="$PY -B $N/cl169_wrap158.py --script $N/cl158_posthoc2.py"
A2="--ledger $C2/ledger --cache $C2/cache_v2 --h5 $D/h5_b1/0.h5 --scorer-dir $SC2 --dev-unlock-json $N3/unlock_s2.json"
A3="--ledger $L3 --cache $C2/cache_v2 --h5 $D/h5_b1/0.h5 --scorer-dir $SC3 --dev-unlock-json $N3/unlock_s3.json"
A1="--ledger $L1 --cache $C2/cache_v2 --h5 $D/h5_b1/0.h5 --scorer-dir $SC1 --dev-unlock-json $W1/unlock_scoring.json"
F155="T1_A1_good_action_width.csv T2_A2_candidate_count.csv T3_A3_optimal_action.csv T4_A4_cross_metric.csv T5_A5_concentration.csv T6_extreme_cases.csv RUN_CHECKS.json"
F158="T1_A_swap_vs_deletion.csv T2_B_worst_swap.csv T3_C_constrained_headroom.csv RUN_CHECKS.json"
cat > $N/run.sh <<RUN
cd $N
export CUDA_VISIBLE_DEVICES= PYTHONPATH=$C2/code TMPDIR=$N/tmp
E="env CL155_TOOLS=$C2/code CL155_SCORER=$SC2 CL158_TOOLS=$C2/code CL158_SCORER=$SC2 CL169_TOOLS=$C2/code CL169_SCORER=$SC2"
# ---- stage 0: unit tests (CL155 6, CL158 3, CL169 replay 2; unchanged)
nice -n 19 \$E $PY -B -W ignore -m unittest -v tests.test_cl155_posthoc < /dev/null > $N/tests155.log 2>&1
echo "tests155_rc=\$?" > $N/stage.rc
nice -n 19 \$E $PY -B -W ignore -m unittest -v tests.test_cl158_posthoc2 < /dev/null > $N/tests158.log 2>&1
echo "tests158_rc=\$?" >> $N/stage.rc
nice -n 19 \$E $PY -B -W ignore -m unittest -v tests.test_cl169_replay < /dev/null > $N/tests169.log 2>&1
echo "tests169_rc=\$?" >> $N/stage.rc
grep -q "^tests155_rc=0\$" $N/stage.rc && grep -q "^tests158_rc=0\$" $N/stage.rc && grep -q "^tests169_rc=0\$" $N/stage.rc || exit 0
# ---- stage 1: wrapper tests (no truth read; replay from the existing CL169 stores)
$PY -B $N/cl169_checks.py t2make $N/t2 $S151/out/SUMMARY.json $S152/out/T2_B2.csv > $N/t2/t2make.json 2>&1
( nice -n 19 $R155 --store $N3/store/store_s2.npz --m-reading A --wrap-log $N/t1/cl155_wrap.json $A2 --windows $S151/out/windows.csv --cl152-windows $S152/out/window_quantities.csv --actions $S151/out/actions.csv --out $N/t1/cl155/out < /dev/null > $N/t1/cl155.stdout 2> $N/t1/cl155.stderr; echo "t1s2_cl155_rc=\$?" >> $N/stage.rc ) &
( nice -n 19 $R158 --store $N3/store/store_s2.npz --m-reading A --wrap-log $N/t1/cl158_wrap.json $A2 --actions $S151/out/actions.csv --cl152-windows $S152/out/window_quantities.csv --cl152-bands $S152/out/BANDS.json --cl152-t2 $S152/out/T2_B2.csv --cl155-t4 $O155/out/T4_A4_cross_metric.csv --out $N/t1/cl158/out < /dev/null > $N/t1/cl158.stdout 2> $N/t1/cl158.stderr; echo "t1s2_cl158_rc=\$?" >> $N/stage.rc ) &
( nice -n 19 $R155 --store $N3/store/store_s2.npz --m-reading A --summary $N/t2/SUMMARY_wrong.json --wrap-log $N/t2/cl155_wrap.json $A2 --windows $S151/out/windows.csv --cl152-windows $S152/out/window_quantities.csv --actions $S151/out/actions.csv --out $N/t2/cl155/out < /dev/null > $N/t2/cl155.stdout 2> $N/t2/cl155.stderr; echo \$? > $N/t2/cl155.rc; echo "t2_cl155_rc=\$(cat $N/t2/cl155.rc)" >> $N/stage.rc ) &
( nice -n 19 $R158 --store $N3/store/store_s2.npz --m-reading A --wrap-log $N/t2/cl158_wrap.json $A2 --actions $S151/out/actions.csv --cl152-windows $S152/out/window_quantities.csv --cl152-bands $S152/out/BANDS.json --cl152-t2 $N/t2/T2_B2_wrong.csv --cl155-t4 $O155/out/T4_A4_cross_metric.csv --out $N/t2/cl158/out < /dev/null > $N/t2/cl158.stdout 2> $N/t2/cl158.stderr; echo \$? > $N/t2/cl158.rc; echo "t2_cl158_rc=\$(cat $N/t2/cl158.rc)" >> $N/stage.rc ) &
for M in A B; do
( nice -n 19 $R155 --store $N3/store/store_s3.npz --m-reading \$M --wrap-log $N/t1s3/cl155_\$M.wrap.json $A3 --windows $W3/scoring/out/windows.csv --cl152-windows $W3/desc/out/window_quantities.csv --actions $W3/scoring/out/actions.csv --out $N/t1s3/cl155_\$M/out < /dev/null > $N/t1s3/cl155_\$M.stdout 2> $N/t1s3/cl155_\$M.stderr; echo "t1s3_cl155_\${M}_rc=\$?" >> $N/stage.rc ) &
done
wait
for M in A B; do
( nice -n 19 $R158 --store $N3/store/store_s3.npz --m-reading \$M --summary $W3/scoring/out/SUMMARY.json --wrap-log $N/t1s3/cl158_\$M.wrap.json $A3 --actions $W3/scoring/out/actions.csv --cl152-windows $W3/desc/out/window_quantities.csv --cl152-bands $W3/desc/out/BANDS.json --cl152-t2 $W3/desc/out/T2_B2.csv --cl155-t4 $N/t1s3/cl155_A/out/T4_A4_cross_metric.csv --out $N/t1s3/cl158_\$M/out < /dev/null > $N/t1s3/cl158_\$M.stdout 2> $N/t1s3/cl158_\$M.stderr; echo "t1s3_cl158_\${M}_rc=\$?" >> $N/stage.rc ) &
done
wait
$PY -B $N/cl169_checks.py compare $N/t1/cl155/out $O155/out $F155 > $N/t1/compare_cl155.json 2>&1
$PY -B $N/cl169_checks.py compare $N/t1/cl158/out $O158/out $F158 > $N/t1/compare_cl158.json 2>&1
for M in A B; do
$PY -B $N/cl169_checks.py compare $N/t1s3/cl155_\$M/out $N3/s3/cl155_\$M/out $F155 > $N/t1s3/compare_cl155_\$M.json 2>&1
$PY -B $N/cl169_checks.py compare $N/t1s3/cl158_\$M/out $N3/s3/cl158_\$M/out $F158 > $N/t1s3/compare_cl158_\$M.json 2>&1
done
$PY -B $N/cl169_checks.py gate $N/t1/compare_cl155.json $N/t1/compare_cl158.json \$(cat $N/t2/cl155.rc) \$(cat $N/t2/cl158.rc) $N/stage.rc > $N/gate_s2.json 2>&1
echo "gate_s2_rc=\$?" >> $N/stage.rc
for M in A B; do
$PY -B $N/cl169_checks.py gate $N/t1s3/compare_cl155_\$M.json $N/t1s3/compare_cl158_\$M.json \$(cat $N/t2/cl155.rc) \$(cat $N/t2/cl158.rc) $N/stage.rc > $N/gate_s3_\$M.json 2>&1
echo "gate_s3_\${M}_rc=\$?" >> $N/stage.rc
done
grep -q "^gate_s2_rc=0\$" $N/stage.rc && grep -q "^gate_s3_A_rc=0\$" $N/stage.rc && grep -q "^gate_s3_B_rc=0\$" $N/stage.rc || exit 0
# ---- stage 2: seed-1 truth read once (CL182 §2)
echo "store_s1_start=\$(date -Iseconds)" >> $N/stage.rc
/usr/bin/time -v -o $N/store/store_s1.time nice -n 19 $PY -B $N/cl169_store.py $A1 --out $N/store/store_s1.npz < /dev/null > $N/store/store_s1.json 2> $N/store/store_s1.stderr
echo "store_s1_rc=\$?" >> $N/stage.rc
echo "store_s1_end=\$(date -Iseconds)" >> $N/stage.rc
grep -q "^store_s1_rc=0\$" $N/stage.rc || exit 0
sha256sum $N/store/store_s1.npz > $N/store/store_s1.sha256
# ---- stage 3: store check vs actions.csv and ledger
nice -n 19 $PY -B $N/cl182_store_check.py $N/store/store_s1.npz $W1/scoring/out/actions.csv $L1 $N > $N/store/store_check.json 2> $N/store/store_check.stderr
echo "store_check_rc=\$?" >> $N/stage.rc
grep -q "^store_check_rc=0\$" $N/stage.rc || exit 0
# ---- stage 4: wait for seed-1 descriptives, then CL155 A/B, CL158 A/B (single run each)
n=0; while ! grep -q "^run_rc=" $W1/desc/stage.rc 2>/dev/null && [ \$n -lt 240 ]; do sleep 30; n=\$((n+1)); done
grep -q "^run_rc=0\$" $W1/desc/stage.rc || { echo "desc_not_ok=1" >> $N/stage.rc; exit 0; }
sha256sum $W1/desc/out/window_quantities.csv $W1/desc/out/BANDS.json $W1/desc/out/T2_B2.csv $W1/desc/out/T3_B4.csv > $N/s1/desc_inputs.sha256
echo "s1_start=\$(date -Iseconds)" >> $N/stage.rc
for M in A B; do
( /usr/bin/time -v -o $N/s1/cl155_\$M.time nice -n 19 $R155 --store $N/store/store_s1.npz --m-reading \$M --wrap-log $N/s1/cl155_\$M.wrap.json $A1 --windows $W1/scoring/out/windows.csv --cl152-windows $W1/desc/out/window_quantities.csv --actions $W1/scoring/out/actions.csv --out $N/s1/cl155_\$M/out < /dev/null > $N/s1/cl155_\$M.stdout 2> $N/s1/cl155_\$M.stderr; echo "s1_cl155_\${M}_rc=\$?" >> $N/stage.rc ) &
done
wait
for M in A B; do
( /usr/bin/time -v -o $N/s1/cl158_\$M.time nice -n 19 $R158 --store $N/store/store_s1.npz --m-reading \$M --summary $W1/scoring/out/SUMMARY.json --wrap-log $N/s1/cl158_\$M.wrap.json $A1 --actions $W1/scoring/out/actions.csv --cl152-windows $W1/desc/out/window_quantities.csv --cl152-bands $W1/desc/out/BANDS.json --cl152-t2 $W1/desc/out/T2_B2.csv --cl155-t4 $N/s1/cl155_A/out/T4_A4_cross_metric.csv --out $N/s1/cl158_\$M/out < /dev/null > $N/s1/cl158_\$M.stdout 2> $N/s1/cl158_\$M.stderr; echo "s1_cl158_\${M}_rc=\$?" >> $N/stage.rc ) &
done
wait
echo "s1_end=\$(date -Iseconds)" >> $N/stage.rc
echo "all_done=1" >> $N/stage.rc
RUN
cat $N/run.sh | cut -c1-200; sha256sum $N/run.sh
nohup setsid sh $N/run.sh < /dev/null > $N/run_wrapper.log 2>&1 &
echo $! > $N/run.pid
sleep 10; ps -o pid,lstart,stat,args --ppid $(cat $N/run.pid) | cut -c1-150
date -Iseconds
echo === end
