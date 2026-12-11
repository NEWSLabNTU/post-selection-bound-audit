nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL539 ruling 1: hold CL308 chain W2B at the next stage entry after a partition review that does not match.
# NOT TO BE SENT until the reviewer has approved this file's SHA-256, and then only for such a mismatch.
# Writes one new file, never overwrites, sends no signal, writes no YIELD, touches nothing else.  Every path is literal.
# exit 0 written; 3 no status directory; 4 file exists or cannot be created; 5 seal already started (ruling 1: do not
# interrupt, report); 6 stages.log unreadable; 7 written but could not be shown.
set -u -C
if [ ! -d /home/thsxw/cl131/cl308_womd_noise_w1/work/status ]; then
  echo "NOT WRITTEN: no status directory"
  exit 3
fi
grep -q ' seal_20261008 start ' /home/thsxw/cl131/cl308_womd_noise_w1/work/status/stages.log
case $? in
  0) echo "NOT WRITTEN: seal already started"; exit 5;;
  1) : ;;
  *) echo "NOT WRITTEN: stages.log unreadable"; exit 6;;
esac
if ! printf '%s partition review mismatch; hold before the next stage (CL539 ruling 1); cleared only by the reviewer\n' "$(date -Ins)" > /home/thsxw/cl131/cl308_womd_noise_w1/work/status/STOP_review_20261008; then
  echo "NOT WRITTEN: file exists or cannot be created"
  exit 4
fi
ls -l /home/thsxw/cl131/cl308_womd_noise_w1/work/status/STOP_review_20261008 || exit 7
sha256sum /home/thsxw/cl131/cl308_womd_noise_w1/work/status/STOP_review_20261008 || exit 7
echo "WRITTEN"
echo "=== end"
