nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 supplement 08: read-only.  Signal masks of the r4 run's processes (SIGINT = bit 1, mask 0x2).  No signals sent.
date -Iseconds
for p in $(ps -eo pid,args | grep -E "run_r4.s[h]|tests.test_cl739_supp08_r[2]|cl162.run_planted --feature[s]" | awk '{print $1}'); do
  echo "pid $p: $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-120)"
  grep -E "^(SigIgn|SigCgt|SigBlk):" /proc/$p/status
done
date -Iseconds
echo === end
