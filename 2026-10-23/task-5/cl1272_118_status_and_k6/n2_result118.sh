set -eu
date -Is
cd /home/thsxw/dense_n2zero118_20261214
sha256sum code/n2zero_job.sh code/total_n2.py ../dense_subset118_20261214/code/subset_job.sh
awk '/ JOB_START session /{s=""} / TOTAL_N2 | GATE_V_HIT | LANE_END | JOB_END /{s=s $0 "\n"} END {printf "%s",s}' job.log
if [ -f FINISHED_36 ]; then
  t=$(ls -d sessions/*/TOTAL.json | tail -n 1)
  sha256sum "$t"
  grep -E '"(2026100[678]|expected_rows_per_seed|rows|bitwise_equal|rows_not_equal|windows_not_equal|first_choice_differs|max_m|bad|one_shard_missing|exit)" *:' "$t"
else
  printf '%s\n' 'FINISHED_36 absent'
fi
date -Is
