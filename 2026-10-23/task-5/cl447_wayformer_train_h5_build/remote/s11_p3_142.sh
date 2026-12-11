# CL447 supplement 11 step 1 (read-only): batch 0001 product already on 142, its file SHAs; load
nvidia-smi -L
date -Iseconds; getconf _NPROCESSORS_ONLN; uptime
ls /tmp3/thsxw_wf/data
for d in /tmp3/thsxw_wf/data/train-s02-batch-0001-*; do
  echo "## $d"; ls -la $d | cut -c1-160
  for f in 0.h5 file_list.pkl provenance.jsonl expected_set.json verification.json full_sample.json identities.json; do [ -f $d/$f ] && nice -n 19 sha256sum $d/$f; done
done
ps -eo user,pcpu,ni --no-headers | awk '{u[$1]+=$2} END{for (k in u) if (u[k]>50) printf "cpu %s %.0f%%\n", k, u[k]}'
date -Iseconds
