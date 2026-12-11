nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL539 ruling 1: the hold's preconditions now, and its state after any use (exit 4 / 7 or a lost connection of
# s87_hold_review mean "state unknown"; this reading decides).  Read-only; writes nothing.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status
echo "NOW $(date -Ins)"
echo "D admission.py $(sha256sum < "$T/code/admission.py" | cut -c1-64)"
echo "D sandbox.sh $(sha256sum < "$T/code/sandbox.sh" | cut -c1-64)"
n=$(grep -c ' seal_20261008 start ' "$S/stages.log"); echo "SEAL_START_LINES $n rc=$?"
if [ -e "$S/STOP_review_20261008" ]; then
  echo "HOLD present $(stat -c '%s %U' "$S/STOP_review_20261008") $(sha256sum < "$S/STOP_review_20261008" | cut -c1-64)"
else
  echo "HOLD absent"
fi
if [ -w "$S" ]; then echo "STATUS_DIR writable"; else echo "STATUS_DIR not-writable"; fi
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
grep -E " (pos_20261008_[A-Za-z0-9_]+|seal_20261008|accept_20261008) |chain halted" "$S/stages.log" | tail -n 4 | sed 's/^/STAGES /'
echo "=== end"
