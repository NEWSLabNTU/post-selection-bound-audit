# CL521 section 2 point 1, host 243. Read-only query: existence, file facts, run records. No tensor is loaded. Writes nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
NAME=initial_model_state.pt
echo "QUERY_START|$(hostname)|$(date -Iseconds)"
found=
sweep() {
  root=$1
  depth=$2
  limit=$3
  if [ ! -d "$root" ]; then echo "SWEEP|$root|no_such_root|0"; return; fi
  t0=$SECONDS
  got=$(timeout "$limit" nice -n 19 ionice -c2 -n7 find "$root" -xdev -maxdepth "$depth" -type d \( -iname '*confirm*' -o -iname '*sealed*' -o -iname '*truth*' -o -iname '*label*' -o -iname 'env' -o -iname 'envs' -o -iname 'miniforge3' -o -iname 'miniconda3' -o -iname 'anaconda3' -o -iname 'site-packages' -o -iname '.git' -o -iname '.cache' -o -iname '__pycache__' -o -iname 'repos' -o -iname 'h5_trainorder*' -o -iname 'scenarionet*' -o -iname '*h5_serial*' -o -iname 'cache_v2' -o -iname '.vscode-server' -o -iname 'node_modules' \) -prune -o -name "$NAME" -print 2>&1)
  rc=$?
  echo "SWEEP|$root|rc=$rc|$((SECONDS-t0))|maxdepth=$depth|limit_s=$limit"
  while IFS= read -r line; do
    case $line in
      "") ;;
      /*"/$NAME") found="$found ${line%/*}";;
      *) echo "SWEEP_MSG|$root|$line";;
    esac
  done <<< "$got"
}
rd() { nice -n 19 ionice -c2 -n7 dd if="$1" iflag=noatime bs=1M status=none; }
facts() {
  d=$1
  if ! st=$(stat -c '%F' "$d" 2>&1); then echo "DIR|$d|unavailable|$st"; return; fi
  echo "DIR|$d|present|$st"
  if st=$(stat -c '%s|%y|%U' "$d/$NAME" 2>&1); then
    echo "STATE|$d|present|$st|$(rd "$d/$NAME" | sha256sum | cut -c1-64)"
  else
    echo "STATE|$d|unavailable|$st"
  fi
  if [ -f "$d/run_record.json" ]; then
    echo "RECORD|$d|$(rd "$d/run_record.json" | sha256sum | cut -c1-64)|$(rd "$d/run_record.json" | base64 -w0)"
  fi
  if [ -f "$d/run_events.jsonl" ]; then
    echo "SEEDED|$d|$(rd "$d/run_events.jsonl" | grep '"seeded"' | base64 -w0)"
  fi
  if [ -f "$d/param_sha.json" ]; then
    echo "PARAM|$d|$(rd "$d/param_sha.json" | sha256sum | cut -c1-64)"
  fi
}
sweep /mnt/disk1/thsxw/unitraj_av2_v1/runtime 7 50
sweep /home/thsxw 8 40
all="/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r4w/w-t4-a/runs/56f2f5b8926f4b10b1877cb5fb6f10a1 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r4w/w-t4-b/runs/ac1c3ec379044ae0ba12fcd3c022155c /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r5w/x-t4-a/runs/d275db0966d044f597416277b9c7d898 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r5w/x-t4-b/runs/e7c746d35e78453c85a1d19afa0ccf8f /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r5w/x-t5-part/runs/2fdfee7432ba427d82258d04572cfcd6 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_r5w/x-t6-whole/runs/5962d256bae94273bfdc0159434a1218 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t7/t7-c128/runs/4d3438a88539417390c6011579e2ec34 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t7/t7-c64/runs/d67e936e7ef84006806616dfa02fc15b /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t7/t7-part/runs/70a4a416ad964f03b259c7bbce0c8ff5 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t7/t7-rep/runs/262d48993e3547d09f33f33c6788bae2 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_t8/t8-full/runs/22718d6974f04161ab5854b0c6e9b535 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_tpack/t2-trainer/runs/f67441e673b943c09d6ac4ddd7a9fa79 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_tpack/t3-data/runs/d51ab35f811c4d99bc02ab8cd7f25dce /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w0-f/runs/5165e4642b284c50a085591b3dec1ef1 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w0-r/runs/5db34927b2aa4e94818f9538b4eb2818 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w2-f/runs/d51ef03b4c7b48728d9c2d018f297200 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w2-r/runs/3eee4f9d4096447fb83af8c7791540c7 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w4-f/runs/8132bfa15f294804ba70abe5db4c28c8 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w4-r/runs/9acf8af8d4f0466796223f5a8ed26e3d /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w8-f/runs/3c5b8140c54e47e4a5e46ce2ea124e0a /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b1-w8-r/runs/eb8a1ac4f5bd487a911c1c99878b4ebc /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b2b-sel/runs/933b81bdcc5b46838d21fc87111437f8 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-b2b-w0/runs/3285a61610e44a4daa962b5babe8802f /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-part/runs/30db5c0dcf5f496389c7623ef35ad3e3 /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL98_wk_r2/wk-rep/runs/ad707b5539354c72a910ad82e56e3816 $found"
for d in $(printf '%s\n' $all | sort -u); do facts "$d"; done
echo "QUERY_END|$(date -Iseconds)"
