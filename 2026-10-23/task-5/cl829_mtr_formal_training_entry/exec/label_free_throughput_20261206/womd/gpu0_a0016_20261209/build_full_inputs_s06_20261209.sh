set -eu
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R"
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
df -B1 --output=avail "$R"
test ! -e inputs_full_s06_20261209
test ! -e run_build_full_s06_20261209.sh
test ! -e logs/build_full_s06_20261209.log
printf '%s\n' '576cde34b36cc5033d8466714aca2475d442afa4c0957f2581aae55786246b58  code/derived/build_womd_inputs_r2.py' | sha256sum -c -
cat > run_build_full_s06_20261209.sh <<'FULL_INPUT'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=
date -Iseconds
nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/build_womd_inputs_r2.py --cache /mnt/evo/thsxw/womd_eval/formal_v1/cache --h5-dir /home/thsxw/cl722_supp06_20261129/eval_history_map --out inputs_full_s06_20261209 --formal-action-target 3150786
rc=$?
echo "FULL_INPUT_EXIT=$rc"
date -Iseconds
exit "$rc"
FULL_INPUT
nohup setsid bash run_build_full_s06_20261209.sh > logs/build_full_s06_20261209.log 2>&1 < /dev/null &
echo "FULL_INPUT_PID=$!"
sleep 2
tail -5 logs/build_full_s06_20261209.log
