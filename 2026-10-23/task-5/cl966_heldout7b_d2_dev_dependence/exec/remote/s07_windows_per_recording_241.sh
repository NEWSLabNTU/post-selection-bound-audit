# CL966 segment A, diagnosis of the P7 must-fail result: evaluation windows per recording and recordings per
# vehicle-day, from the label-free features file eval_windows.csv.  Read-only, nice 19.
date '+%F %T %z'
F=/home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv
sha256sum "$F"
head -1 "$F"
nice -n 19 awk -F, 'NR==1{for(i=1;i<=NF;i++){if($i=="recording_id")r=i; if($i=="vehicle_day")d=i}; next}
  {n[$r]++; day[$r]=$d; w++}
  END{for(k in n){c[n[k]]++; rd[day[k]]++; wd[day[k]]+=n[k]};
      printf "windows %d recordings %d\n", w, length(n);
      for(x in c) printf "windows_per_recording %s : %d recordings\n", x, c[x];
      for(dd in rd) printf "day %s recordings %d windows %d\n", dd, rd[dd], wd[dd]}' "$F" | sort
date '+%F %T %z'
