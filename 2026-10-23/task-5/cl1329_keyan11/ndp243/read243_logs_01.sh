# 243, read-only, research 11 (coordination). Reads the two job logs named in the access block of
# SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md and nothing else: no run folder, no check record,
# no per-row file, no ledger. Starts nothing.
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
  echo "## lines of other kinds than the shard cycle"
  grep -vnE ' (SHARD_START|SHARD_CHECK|SHARD_DONE|SHARD_END|RATE|CARD_MEMORY|GATE_R_HIT|SEED_TOTAL|SEED_DONE|WAIT_CARD) ' "$f" | cut -c1-260 | head -n 60
  echo "## SHARD_CHECK"
  grep -n ' SHARD_CHECK ' "$f"
  echo "## GATE_R_HIT"
  grep -n ' GATE_R_HIT ' "$f"
  echo "## SEED_TOTAL"
  grep -n ' SEED_TOTAL ' "$f" | sed -E 's/"shard_digests": \[[^]]*\]//'
  echo "## SEED_DONE and JOB_END"
  grep -nE ' (SEED_DONE|JOB_END) ' "$f"
done
date -Is
