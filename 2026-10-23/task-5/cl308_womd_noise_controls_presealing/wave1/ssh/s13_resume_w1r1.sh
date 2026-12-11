nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 resume run w1r1 (PROMPT_CL308_WAVE1_RESUME 7cf478b7..., RULINGS 1449 5634f7cf...).  Steps 6-7:
# per-file code check (stop on any change), receipt check, K test inventory + delete (own files), retire YIELD and
# old K run state into ctl/run0_archive, write the resume record, launch chain A2 = k -> pseudo (unchanged code).
set -u
T=/home/thsxw/cl131/cl308_womd_noise_w1; C=$T/code; W=$T/work; S=$W/status; A=$T/ctl/run0_archive
date -Ins
cat > $T/ctl/expect_manifest_w1r1.sha256 <<'MAN'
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
echo "--- per-file code check"
( cd "$C" && sha256sum -c $T/ctl/expect_manifest_w1r1.sha256 ) ; RCC=$?
cmp -s $T/ctl/expect_manifest_w1r1.sha256 "$T/ctl/manifest_s03.sha256" && echo "deployed manifest file identical" || echo "deployed manifest file DIFFERS"
awk '{print $2}' $T/ctl/expect_manifest_w1r1.sha256 > $T/ctl/expect_names_w1r1.txt
echo "extra files:"; ( cd "$C" && find . -type f | sed 's|^\./||' | sort ) | grep -vxF -f $T/ctl/expect_names_w1r1.txt | grep -v __pycache__ || echo none
sha256sum $T/ctl/expect_manifest_w1r1.sha256
[ "$RCC" = 0 ] || { echo "STOP: deployed code changed"; exit 3; }
echo "--- receipts"
sha256sum $W/gates/GATE_ROSTER.json $W/gates/GATE_P.json $W/gates/GATE_T.json $W/gates/GATE_U.json $W/gates/DENIAL_TEST.json
ls $W/gates
ls "$S"/STOP* 2>/dev/null && { echo "STOP record present"; exit 3; }
ps -o pid,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep && { echo "STOP: a cl308 process is running"; exit 3; }
mkdir "$A" || { echo "archive exists"; exit 3; }
echo "--- K test inventory (run 0, voided)"
( cd "$W/ktest" && find . -type f -printf '%s\t' -exec sha256sum {} \; | sed 's/  \./\t./' | sort -k3 ) > "$A/KTEST_INVENTORY.tsv"
wc -l < "$A/KTEST_INVENTORY.tsv"; awk -F'\t' '{s+=$1} END {print "bytes", s}' "$A/KTEST_INVENTORY.tsv"
find "$W/ktest" -type d | sort
cat "$A/KTEST_INVENTORY.tsv"
sha256sum "$A/KTEST_INVENTORY.tsv"
rm -rf /home/thsxw/cl131/cl308_womd_noise_w1/work/ktest && echo "ktest deleted at $(date -Ins)"
echo "--- retire YIELD and run-0 K state"
mv "$S/YIELD" "$A/YIELD.run0"
for f in k.start k.end k.rc k.pid chain_A.out; do mv "$S/$f" "$A/$f.run0"; done
mv "$W/logs/k.log" "$A/k.log.run0"
sha256sum "$A"/*
cat > "$S/RESUME_w1r1.json" <<REC
{"run": "w1r1", "kind": "separately identified, label-free resume (spec section 5)", "time": "$(date -Ins)",
 "yield_removed_reason": "reviewer ruling: resume once training precondition holds (epochs 58,59 started after 14:36: 17.04, 16.98 min, mean 17.01 < 41.92)",
 "dispatch": "PROMPT_CL308_WAVE1_RESUME.md 7cf478b7ef0f979ae55ee0bed37770f794bd55b360523e2db9c81c0f77cccfb9",
 "rulings": "RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md 5634f7cf50ac1bbe7cfdca1302683a529bd826f7fb4e9dad61bbd316d01aaf89",
 "code": "unchanged, deploy_s03 manifest per-file verified", "reused_receipts": ["ROSTER", "P", "T", "U"],
 "k": "from scratch, run-0 test files inventoried in ctl/run0_archive/KTEST_INVENTORY.tsv and deleted",
 "io": "nice 19, ionice -c3, one worker, single thread"}
REC
python3 -c "import json;json.load(open('$S/RESUME_w1r1.json'));print('resume record ok')"
sha256sum "$S/RESUME_w1r1.json"
echo "$(date -Ins) RESUME w1r1: YIELD retired to ctl/run0_archive (rulings 5634f7cf..., dispatch 7cf478b7...); K restarts from scratch" >> "$S/stages.log"
cat > "$T/ctl/plan_A2.txt" <<PLAN
k cpu 20000000000 -I -B $C/cl308_cpu.py k
pseudo cpu 1000000000 -I -B $C/cl308_cpu.py pseudo
PLAN
sha256sum "$T/ctl/plan_A2.txt"
python3 "$C/admission.py" entry precheck_A2 cpu 20000000000
nohup setsid bash "$C/chain.sh" "$T/ctl/plan_A2.txt" > "$S/chain_A2.out" 2>&1 < /dev/null &
echo "chain A2 pid $!"
sleep 30
tail -n 4 "$S/stages.log"; tail -n 1 "$S/admission.jsonl" | cut -c1-900; tail -n 3 "$W/logs/k.log"
ps -o pid,ni,stat,args -u thsxw --no-headers | grep -E "cl308" | grep -v grep | cut -c1-160
cat /proc/$(pgrep -u thsxw -f "cl308_cpu.py k" | tail -1)/status 2>/dev/null | grep -E "^Threads"
date -Ins
echo === end
