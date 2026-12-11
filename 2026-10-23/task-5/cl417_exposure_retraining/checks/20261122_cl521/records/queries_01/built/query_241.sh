# CL521 section 2 point 1, host 241. Read-only query: existence, file facts, run records. No tensor is loaded. Writes nothing.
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
sweep /mnt/evo/thsxw 10 80
sweep /home/thsxw 10 80
sweep /mnt/disk1/thsxw 10 40
all="/mnt/evo/thsxw/cl117_dev/runtime/seg_a01/cl117-seg-241-s20261006/runs/42358dd1e47341caafbcf7c220a12cc0 /mnt/evo/thsxw/cl117_dev/runtime/seg_a02/cl117-seg-241-s20261006/runs/dbc9a977ee354a25a374cf5002217e34 /mnt/evo/thsxw/cl117_dev/diag/init_01/entry /mnt/evo/thsxw/cl117_dev/diag/init_01/nocuda /mnt/evo/thsxw/cl117_dev/diag/init_01/nocuda_avx2 /mnt/evo/thsxw/cl117_dev/diag/init_01/nocuda_default /home/thsxw/womd_training/cl213/restart_v2/short_a/runtime/short_a/runs/5460fbadb901402faf29293e7671699a /home/thsxw/womd_training/cl213/restart_v2/short_b/runtime/short_b/runs/f5e55397abc6455e90709ea8a32b39eb $found"
for d in $(printf '%s\n' $all | sort -u); do facts "$d"; done
echo "QUERY_END|$(date -Iseconds)"
