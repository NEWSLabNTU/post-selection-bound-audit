set -u
umask 077
# CL999A P1 diagnostic (read-only, prints only). P1 flagged code/prelabel.py; show the raw trace lines and every
# trace line whose path carries a driver deny token, successful or not, plus the digest of the opened module file.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
cd /home/thsxw/cl999_glue_rehearsal/r1 || exit 1
echo "== trace lines naming prelabel.py"
grep -n 'prelabel' private/read.trace | head -20
echo "== count of trace lines per deny token (any result)"
for t in '.h5' truth unlock label sealed confirmation judgement scenario real_fit cl149_seed2_usability_gate; do
  printf '%s: ' "$t"; grep -c -F -- "$t" private/read.trace || true
done
echo "== distinct paths in trace lines carrying a deny token"
grep -o -E '"[^"]*(\.h5|truth|unlock|label|sealed|confirmation|judgement|scenario|real_fit|cl149_seed2_usability_gate)[^"]*"' private/read.trace | sort | uniq -c | head -40
echo "== digest of the code-root module"
sha256sum code/prelabel.py
