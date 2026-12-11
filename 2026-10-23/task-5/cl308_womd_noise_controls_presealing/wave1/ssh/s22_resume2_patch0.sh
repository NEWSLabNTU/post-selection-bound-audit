nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume run w1r2 (dispatch PROMPT_CL308_WAVE1_RESUME2 0a09d25a...; rulings 2353 af256c88..., 0025 34d265b1...,
# gate record efcc538a...).  Section 2: per-file code check (only the ruled admission.py change may differ), K test
# inventory + delete (own files), archive YIELD and K run-w1r1 state into ctl/run1_archive, resume record, chain A3.
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; A=$T/ctl/run1_archive
PATCH=0
date -Ins
ls "$S"/STOP* 2>/dev/null && { echo "STOP record present"; exit 3; }
ps -o pid,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep && { echo "STOP: a cl308 process is running"; exit 3; }
echo "--- per-file code check against deploy_s03"
cat > $T/ctl/expect_manifest_w1r2.sha256 <<'MAN'
231c41120166a450b891c40ea94c49e3b8d05f40382841ee98dc74e9915e6bb1  admission.py
27a3a34bb511d0800aafe5015bfcb00e522362cbcc9c85d4e7f7c818ee29d36b  chain.sh
a082da3f9445812366ae616bfa1e88b104dc241da7cb6a17ddec21ac573ec6d1  cl308_common.py
e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7  cl308_config.json
2a59b539503ee48a7c54b2dd6d8ab9218bb85adb8f2361ae955759a15f04a6dd  cl308_consumer.py
52e8078bb71e3f9e11993eb7222c76fea3ca91cc15ae9e564914ad89952e98bc  cl308_cpu.py
2b76c78a5139a6341bb8dddc896249a5cbb491ebdff2ab2950f2c49a83b45ba8  cl308_forward.py
20b07f9b8fa053ad45750fb78c0a26340d5947f3ac8395f8c058e27c7ad6ba24  cl308_gpu.py
87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987  cl308_kernel.py
b4837097e0f49dea6db22b43f9a3343653502baef9c12e5771e1770613034184  cl308_trace.py
4123757d523d2ef26787df0dba1d29ff586e5c2245c88960af6e0c50c24160a8  denial_test.py
4e9adaebb139c81c882f8d76204b87144fc963152356259f7ef0c900b5d9d62c  inspect_roster.py
857402055cc2948fcc9bca5c01d9d8cd89bf06feb9b50b0dbc3d1edc059857d5  sandbox.sh
d7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e  stage.sh
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  tests/__init__.py
11dd01198c08fc01db344892b693609ae39438611f53ff7983438427e71379d0  tests/cl308_reference.py
MAN
( cd "$C" && sha256sum -c $T/ctl/expect_manifest_w1r2.sha256 ); RCC=$?
awk '{print $2}' $T/ctl/expect_manifest_w1r2.sha256 > $T/ctl/expect_names_w1r2.txt
echo "extra files:"; ( cd "$C" && find . -type f | sed 's|^\./||' | sort ) | grep -vxF -f $T/ctl/expect_names_w1r2.txt | grep -v __pycache__ || echo none
[ "$RCC" = 0 ] || { echo "STOP: deployed code differs from deploy_s03"; exit 3; }
if [ "$PATCH" = 1 ]; then
  echo "--- ruled admission.py change (00:25 item 3)"
  echo "" | base64 -d > $T/ctl/admission_w1r2.py
  echo "d922ac9682f3c4853f936293b5a59ec233f92ad6beb2827eab0bf7feb0005e6b  $T/ctl/admission_w1r2.py" | sha256sum -c || exit 3
  diff -u "$C/admission.py" $T/ctl/admission_w1r2.py > $T/ctl/admission_w1r2.diff; sha256sum $T/ctl/admission_w1r2.diff; cat $T/ctl/admission_w1r2.diff
  cp -p "$C/admission.py" $T/ctl/admission_s03.py
  chmod u+w "$C" "$C/admission.py" && cp $T/ctl/admission_w1r2.py "$C/admission.py" && chmod a-w "$C/admission.py" "$C"
  cat > $T/ctl/manifest_w1r2.sha256 <<'MAN'
d922ac9682f3c4853f936293b5a59ec233f92ad6beb2827eab0bf7feb0005e6b  admission.py
27a3a34bb511d0800aafe5015bfcb00e522362cbcc9c85d4e7f7c818ee29d36b  chain.sh
a082da3f9445812366ae616bfa1e88b104dc241da7cb6a17ddec21ac573ec6d1  cl308_common.py
e713eff6c7cceb4bf08a84ecca01d1dd757ceab3513f3157a4b10de6c2a20cb7  cl308_config.json
2a59b539503ee48a7c54b2dd6d8ab9218bb85adb8f2361ae955759a15f04a6dd  cl308_consumer.py
52e8078bb71e3f9e11993eb7222c76fea3ca91cc15ae9e564914ad89952e98bc  cl308_cpu.py
2b76c78a5139a6341bb8dddc896249a5cbb491ebdff2ab2950f2c49a83b45ba8  cl308_forward.py
20b07f9b8fa053ad45750fb78c0a26340d5947f3ac8395f8c058e27c7ad6ba24  cl308_gpu.py
87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987  cl308_kernel.py
b4837097e0f49dea6db22b43f9a3343653502baef9c12e5771e1770613034184  cl308_trace.py
4123757d523d2ef26787df0dba1d29ff586e5c2245c88960af6e0c50c24160a8  denial_test.py
4e9adaebb139c81c882f8d76204b87144fc963152356259f7ef0c900b5d9d62c  inspect_roster.py
857402055cc2948fcc9bca5c01d9d8cd89bf06feb9b50b0dbc3d1edc059857d5  sandbox.sh
d7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e  stage.sh
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  tests/__init__.py
11dd01198c08fc01db344892b693609ae39438611f53ff7983438427e71379d0  tests/cl308_reference.py
MAN
  ( cd "$C" && sha256sum -c $T/ctl/manifest_w1r2.sha256 ) || { echo "STOP: patched code check failed"; exit 3; }
  sha256sum $T/ctl/manifest_w1r2.sha256 $T/ctl/manifest_s03.sha256
fi
echo "--- receipts"
sha256sum $W/gates/GATE_ROSTER.json $W/gates/GATE_P.json $W/gates/GATE_T.json $W/gates/GATE_U.json $W/gates/DENIAL_TEST.json
mkdir "$A" || { echo "archive exists"; exit 3; }
echo "--- K test inventory (run w1r1, voided)"
( cd "$W/ktest" && find . -type f -printf '%s\t' -exec sha256sum {} \; | sed 's/  \./\t./' | sort -k3 ) > "$A/KTEST_INVENTORY.tsv"
wc -l < "$A/KTEST_INVENTORY.tsv"; awk -F'\t' '{s+=$1} END {print "bytes", s}' "$A/KTEST_INVENTORY.tsv"
cat "$A/KTEST_INVENTORY.tsv"
sha256sum "$A/KTEST_INVENTORY.tsv"
rm -rf /home/thsxw/cl131/cl308_womd_noise_w1/work/ktest && echo "ktest deleted at $(date -Ins)"
echo "--- archive YIELD and w1r1 K state"
mv "$S/YIELD" "$A/YIELD.w1r1"
for f in k.start k.end k.rc k.pid chain_A2.out; do mv "$S/$f" "$A/$f.w1r1"; done
mv "$W/logs/k.log" "$A/k.log.w1r1"
sha256sum "$A"/*
cat > "$S/RESUME_w1r2.json" <<REC
{"run": "w1r2", "kind": "separately identified, label-free resume (spec section 5)", "time": "$(date -Ins)",
 "reason": "training of seed 20261008 ended normally (PID 588710 gone, terminal.json completed_finished, epoch=100 checkpoint, 100 checkpoint_complete); training protection line no longer applies (14:49 item 2)",
 "dispatch": "PROMPT_CL308_WAVE1_RESUME2.md 0a09d25a65081f5a1bd5bc5b39735c813708a6e88bd587024827373397aeb003",
 "rulings": ["RULINGS_2026-11-19_2353_cl308_time_line.md af256c88b53b32bca27007e5742d3455bdc5aa1ea5c4acc78042f1b4e25e8d4c",
             "RULINGS_2026-11-20_0025_cl308_supplements_confirmed.md 34d265b18520c4e70de38e4ba7184f9754b4f18847d5459ad00273e30a062c45",
             "GATE_RECORD_CL308_WAVE1_RESUME.md efcc538a34cb3080afeabb12d20e21f4279a80186745d85a5c9b5871fa87c5d0"],
 "code": "deploy_s03 per-file verified; admission.py ruled change applied: $PATCH", "reused_receipts": ["ROSTER", "P", "T", "U"],
 "k": "from scratch; w1r1 test files inventoried in ctl/run1_archive/KTEST_INVENTORY.tsv and deleted",
 "io": "nice 19, one worker, single thread; ionice -c3 at launch, may be changed by ionice -c2 -n7 -p on the worker (ruling 0025 item 4)"}
REC
python3 -c "import json;json.load(open('$S/RESUME_w1r2.json'));print('resume record ok')"
sha256sum "$S/RESUME_w1r2.json"
echo "$(date -Ins) RESUME w1r2: YIELD (w1r1) archived to ctl/run1_archive (dispatch 0a09d25a..., rulings af256c88..., 34d265b1...); K restarts from scratch" >> "$S/stages.log"
cat > "$T/ctl/plan_A3.txt" <<PLAN
k cpu 20000000000 -I -B $C/cl308_cpu.py k
pseudo cpu 1000000000 -I -B $C/cl308_cpu.py pseudo
PLAN
sha256sum "$T/ctl/plan_A3.txt"
python3 "$C/admission.py" entry precheck_A3 cpu 20000000000; echo "admission rc $?"
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_A3.txt" > "$S/chain_A3.out" 2>&1 < /dev/null &
echo "chain A3 pid $!"
sleep 30
tail -n 4 "$S/stages.log"; tail -n 3 "$W/logs/k.log"
ps -o pid,ni,stat,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep | cut -c1-160
date -Ins
echo === end
