# 243, read-only, research 11 (coordination). Version 02 of read243_logs_01.sh: version 01 cut the
# SHARD_RC lines to 260 characters and showed 60 of them, so the forward results could not be
# set beside the checks. Reads the two job logs named in the access block of
# SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md and nothing else. Starts nothing.
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243 || exit 1
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243 || exit 2
date -Is
hostname
for f in job_N1.log job_N2_06.log; do
  echo "#### $f"
  sha256sum "$f"
  wc -l "$f"
  echo "## event counts"
  cut -d' ' -f2 "$f" | sort | uniq -c
  echo "## whole lines of every kind but SHARD_START"
  grep -vn ' SHARD_START ' "$f" | sed -E 's/"shard_digests": \[[^]]*\]//'
  echo "## SHARD_START"
  grep -n ' SHARD_START ' "$f" | cut -c1-330
done
date -Is
