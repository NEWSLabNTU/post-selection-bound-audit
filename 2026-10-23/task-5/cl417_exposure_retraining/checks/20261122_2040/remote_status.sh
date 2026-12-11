# CL417 progress check on 241. Read-only: creates, changes and signals nothing.
# Prints counts, times and process states only; no loss values, labels or results.
export LC_ALL=C
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
W=$H/ctl/watch3
now=$(date +%s)
echo "=== time"
date -Iseconds
uptime
echo "=== gpu"
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader | while IFS=, read -r b p m; do
  p=$(echo $p)
  echo "$b pid=$p mem=$m owner=$(stat -c %U /proc/$p 2>/dev/null) cmd=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null | cut -c1-170)"
done
echo "=== space"
df -B1 /mnt/evo /home
echo "=== M_X v2 liveness"
JP=$(cat $X/code/job/job.pid)
if grep -qa job_formal_local /proc/$JP/cmdline 2>/dev/null; then echo "job=alive pid=$JP"; else echo "job=GONE pid=$JP"; fi
echo "entry_processes=$(pgrep -u thsxw -f "train_entry.py.*$X/code" | wc -l)"
if [ -e $X/code/job/terminal.json ]; then echo "terminal=present"; head -c 1200 $X/code/job/terminal.json; echo; else echo "terminal=absent"; fi
echo "job_err_bytes=$(stat -c %s $X/code/job/job.err)"
echo "=== M_X v2 steps"
SL=$(find $X/runtime -name step_log_rank0.jsonl | head -1)
TL=$(find $X/runtime -name timing_rank0.jsonl | head -1)
LN=$(find $X/runtime -name RUN_LINEAGE.jsonl | head -1)
echo "step_rows=$(wc -l < $SL) planned=413700"
echo "step_log_age_s=$(( now - $(stat -c %Y $SL) ))"
tail -n 1 $SL | grep -oE '"(epoch|batch_idx|global_step)": ?[0-9]+'
echo "loss_fields_read=$(grep -cE '"loss_hex": ?"[0-9a-f]{8}"' $SL)"
echo "loss_nonfinite_float32=$(grep -cE '"loss_hex": ?"[0-9a-f]{4}[89a-f][0-9a-f](7f|ff)"' $SL)"
echo "=== timing"
for n in all 4137 500; do
  if [ $n = all ]; then cat $TL; else tail -n $n $TL; fi | awk -v w=$n '
    { a=$0; b=$0
      sub(/.*"before_batch_s": ?/,"",a); sub(/[,}].*/,"",a)
      sub(/.*"batch_s": ?/,"",b); sub(/[,}].*/,"",b)
      x+=a; y+=b; c++ }
    END { if (c) printf "window=%s rows=%d wait_mean=%.4f compute_mean=%.4f step_mean=%.4f\n",w,c,x/c,y/c,(x+y)/c }'
done
echo "=== lineage and checkpoints"
echo "checkpoint_complete=$(grep -c checkpoint_complete $LN)"
grep checkpoint_complete $LN | tail -n 1 | grep -oE '"(epoch|global_step)": ?[0-9]+'
echo "ckpt_files=$(find $X/runtime -name '*.ckpt' | wc -l) part_files=$(find $X/runtime -name '*.part' | wc -l)"
find $X/runtime -name '*.ckpt' -printf '%T@ %TF %TT %f\n' | sort -n | awk '
  { if (NR>1) printf "%s %s %s interval_s=%.0f\n",$2,substr($3,1,8),$4,$1-p; else printf "%s %s %s first\n",$2,substr($3,1,8),$4
    p=$1; t[NR]=$1 }
  END { if (NR>5) { d=(t[NR]-t[NR-5])/5; e=t[NR]+(100-NR)*d; printf "last5_mean_epoch_s=%.1f finish_epoch=%.0f\n",d,e }
        if (NR>1) { d=(t[NR]-t[1])/(NR-1); e=t[NR]+(100-NR)*d; printf "all_mean_epoch_s=%.1f finish_all=%.0f\n",d,e } }' | while read -r line; do
  echo "$line"
  for v in $line; do case $v in finish_*=*) echo "  ${v%%=*}_at=$(date -d @${v#*=} -Iseconds)";; esac; done
done
echo "gpu_peak_mib=$(grep gpu_sample $X/code/job/job.out | grep -oE '"used_mib": ?[0-9]+' | grep -oE '[0-9]+$' | sort -n | tail -n 1)"
echo "=== watcher v3"
WP=$(cat $W/watch.pid)
if grep -qa watch_241_v3 /proc/$WP/cmdline 2>/dev/null; then echo "watcher=alive pid=$WP"; else echo "watcher=GONE pid=$WP"; fi
cat $W/state.json; echo
echo "state_age_s=$(( now - $(stat -c %Y $W/state.json) ))"
cat $W/watch.log
echo "watch_err_bytes=$(stat -c %s $W/watch.err)"
echo "alerts=$(find $W -maxdepth 1 -name 'ALERT*' | wc -l)"
sha256sum $W/watch_241_v3.py $W/SCRIPT_SHA256.json
echo "=== M_Y readiness"
ls -ld $H/my_r2 $H/smoke
ls $H/my_r2
echo "my_links=$(find $H/my_r2/inputs -type l | wc -l) my_dangling=$(find $H/my_r2/inputs -xtype l | wc -l)"
echo "=== relocated directory"
echo "cache_v2_link=$(readlink /mnt/evo/thsxw/womd_train/cache_v2)"
echo "cache_v2_files=$(find /home/thsxw/cl417_evo_relocated/womd_train/cache_v2 -type f | wc -l)"
echo "=== other armed launchers or GPU jobs of this account"
ps -u thsxw -o pid,etime,cmd | grep -E 'watch|launch|daemon|chain\.sh|wave2|w2b' | grep -v grep | cut -c1-200
echo "=== end"
