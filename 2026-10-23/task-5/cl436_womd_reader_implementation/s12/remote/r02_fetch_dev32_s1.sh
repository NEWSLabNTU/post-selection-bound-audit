# CL436 supplement 12, read-only: the stored S1 products of the stand-in test runs on dev32 (supplement 10, test 1),
# the manifests that bind them, and what the host offers for running the dev33 tests.
set -u
R=/home/thsxw/cl436_womd_reader
cd $R || exit 3
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== host"
date -Ins
nproc
cat /proc/loadavg
grep MemAvailable /proc/meminfo
echo "== harness peak of the earlier run"
grep -E "Maximum resident|Elapsed" t32/harness.time
LIST=""
for run in dev32_4 base160 two110 one110 zero110 large600; do
  b=t32/runs/$run/run
  for s in 20261006 20261007 20261008; do
    LIST="$LIST $b/seed/$s/PROJECTION_SIGN.json $b/seed/$s/SHA256SUMS.txt"
  done
  LIST="$LIST $b/joint/PROJECTION_SIGN.json $b/joint/SHA256SUMS.txt $b/run/STATUS.json"
done
echo "== FILE_SHA_BEGIN"
sha256sum $LIST || exit 4
echo "== FILE_SHA_END"
echo "== B64_BEGIN"
tar -cf - $LIST | gzip -n | base64 -w0
echo
echo "== B64_END"
