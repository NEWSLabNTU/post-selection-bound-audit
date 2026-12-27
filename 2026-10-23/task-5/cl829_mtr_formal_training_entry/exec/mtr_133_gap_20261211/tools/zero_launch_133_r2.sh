set -eu
# CL1017-07 step 1 launcher on 133, r2 (r1 71232a47 never ran). Changes from r1, per supplement CL1017-08 section 2:
# (1) no refusal while the seed-06 middle runs (its processes are only recorded); (2) when the card has < 12288 MiB
# free, the detached runner waits (every 60 s, at most 120 min) instead of refusing. Everything else as r1: zero-amplitude
# N2 for seed 07 on GPU0 against the 32 picked formal windows, card processes recorded before and after.
umask 077
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
date -Iseconds
test "$(sha256sum tools/zero_n2_s07_133.py | cut -d' ' -f1)" = 8457db5acce6e4bf2bc462c9af9ced00e10db458081036771d39665fe8779115
test "$(sha256sum tools/ZERO_N2_WINDOWS_32.json | cut -d' ' -f1)" = 4917fe4ed44522453da3e470e1edac5497a75203680a2d523b53b7c17af23baf
test ! -e zero_n2_01 && test ! -e zero_run.sh
echo "SEED06_PROCS $(pgrep -u thsxw -f 'certificate_middle_20261210/[r]un_middle.py|certificate_tail_5109_5858_20261210/[s]egment.py' | tr '\n' ' ')"
cat > zero_run.sh <<'RUNEOF'
D=/var/tmp/thsxw_mtr_womd07_133_20261211
cd "$D"
export PYTHONPATH="$D/shared/code/derived:$D/shared/repos/MetaDrive:$D/shared/repos/ScenarioNet:$D/tools"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
G="$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)"
apps() { nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do
  u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o=own || o=other; echo "$1 $p,$m,$o"; done; }
for i in $(seq 0 120); do
  m="$(nvidia-smi -i "$G" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')"
  [ "$m" -ge 12288 ] && break
  echo "ZERO_WAIT free_mib $m $(date -Iseconds)"
  [ "$i" -eq 120 ] && { echo "ZERO_GAVE_UP card stayed below 12288 MiB for 120 min $(date -Iseconds)"; exit 3; }
  sleep 60
done
echo "ZERO_RUN_START $(date -Iseconds) gpu $G free_mib $m"
apps APPS_BEFORE
CUDA_VISIBLE_DEVICES="$G" runtime/bin/python -Bu tools/zero_n2_s07_133.py real "$D" tools/ZERO_N2_WINDOWS_32.json zero_n2_01
echo "ZERO_EXIT $? $(date -Iseconds)"
apps APPS_AFTER
RUNEOF
nohup setsid bash zero_run.sh > zero_n2_01.log 2>&1 < /dev/null &
echo "ZERO_SUBMITTED $!"
sleep 30
grep -vE 'UserWarning|IntTensor' zero_n2_01.log | tail -n 6 | cut -c1-300
echo CL1017_07_ZERO_LAUNCH_END
