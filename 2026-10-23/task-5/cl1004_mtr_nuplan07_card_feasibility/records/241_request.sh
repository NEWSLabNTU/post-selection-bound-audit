export LC_ALL=C
date -Is
hostname
nvidia-smi --query-gpu=index,name,uuid,pci.bus_id,memory.total,memory.used,memory.free,utilization.gpu,driver_version --format=csv,noheader,nounits
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_gpu_memory --format=csv,noheader,nounits
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits | sort -un); do
  printf 'PROCESS '; ps -p "$p" -o pid=,user=,etime=,comm=
  if [ "$(stat -c %U "/proc/$p" 2>/dev/null)" = "$(id -un)" ]; then
    printf 'OURS_EXE '; readlink "/proc/$p/exe"
    printf 'OURS_CWD '; readlink "/proc/$p/cwd"
    printf 'OURS_COMMAND_META '; tr '\0' '\n' < "/proc/$p/cmdline" | grep -E '(^|/)(python[^/]*|[^/]+\.py|[^/]+\.json|[^/]+\.yaml)$' | grep -Evi 'truth|sealed|confirmation|judgement' | head -12 | paste -sd' ' -
  fi
done
printf '\nDISK_AND_MOUNT\n'
for m in "$HOME" "$HOME/labdrive_home" /tmp3 /mnt/evo /mnt/p5plus /mnt/wd "/mnt/wd/$(id -un)" /var/tmp /tmp3/thsxw_mtr_formal/nuplan_142_inputs; do
  if test -d "$m"; then
    printf 'EXISTING %s\n' "$m"
    timeout 6 df -B1 -P "$m" | tail -1
    timeout 6 findmnt -n -T "$m" -o TARGET,SOURCE,FSTYPE,OPTIONS | cut -c1-420
  fi
done
printf '\nCUDA_TOOLS\n'
command -v cuobjdump || true
for c in /usr/local/cuda/bin/cuobjdump /usr/local/cuda-12.8/bin/cuobjdump; do test ! -x "$c" || printf '%s\n' "$c"; done
printf '\nENTRY_AND_ENV_CANDIDATES\n'
for r in "$HOME/cl464/venv310/bin/python" "$HOME/cl820" "$HOME/mtr_formal_241" "$HOME/mtr_formal_118" /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry /tmp3/thsxw_cl722_mtr_trial_20261128/src /var/tmp/thsxw_mtr_womd07_139_20261210 /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210; do
  if test -e "$r"; then
    printf 'PRESENT %s\n' "$r"
    test ! -d "$r" || find "$r" -maxdepth 3 \( -iname '*truth*' -o -iname '*sealed*' -o -iname '*confirmation*' -o -iname '*judgement*' \) -prune -o \( -name train_entry.py -o -name entry_launcher.py -o -name '*attention_cuda*.so' -o -name '*knn_cuda*.so' -o -name pyvenv.cfg \) -print | head -22
  fi
done
printf '\nBOUND_ROOT_DIRECTORY_STATUS\n'
for s in $(seq -w 1 20); do
  p="/tmp3/thsxw_mtr_formal/nuplan_142_inputs/train-s02-batch-00$s"
  if test -d "$p"; then printf 'PRESENT %s\n' "$p"; else printf 'MISSING %s\n' "$p"; fi
done
printf '\nOWN_JOBS_PROGRESS\n'
m="$HOME/mtr_formal_241/runs/cl829-mtr-womd-s20261008-a0002"
if test -d "$m"; then find "$m" -maxdepth 3 -name step_log_rank0.jsonl -exec tail -n 1 {} \; ; fi
for f in "$HOME/ndpnet_womd_prep_20261202/formal_08/20261008.log" "$HOME/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008.log"; do
 if test -r "$f"; then echo "$f"; grep -E 'updates|epoch|Epoch|step' "$f" | tail -n 3 | cut -c1-320; fi
done
for f in /mnt/p5plus/thsxw/mtr_womd06_certificate_middle_20261210/run.log /var/tmp/thsxw_mtr_womd07_139_20261210/run.log; do
 if test -r "$f"; then echo "$f"; tail -n 6 "$f" | cut -c1-420; fi
done
date -Is
