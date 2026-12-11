# CL436, CL549 section 4: one read-only reading of code files. Writes no file here, sends no signal, leaves no process.
# Opens exactly three files, named below; nothing on the evaluation-truth side is named.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
CODE=/home/thsxw/cl131/cl196_womd_stage0
B=$UR/unitraj/datasets/base_dataset.py
A=$UR/unitraj/datasets/autobot_dataset.py
W=$CODE/window_candidates_stage0_v2.py
date -Ins
echo "== digests"
sha256sum "$B" "$A" "$W" || { echo "STOP: digest"; exit 4; }
show() {
  echo "== FILE $1 $2"
  echo "classes:"
  grep -n -E '^class ' "$2"
  echo "constructors $(grep -c -E '^[[:space:]]*def __init__[[:space:]]*\(' "$2")"
  echo "== TEXT_BEGIN $1"
  awk '
    /^[ \t]*def __init__[ \t]*\(/ { match($0, /^[ \t]*/); ind = RLENGTH; on = 1; printf "%4d|%s\n", NR, $0; next }
    on {
      if ($0 ~ /^[ \t]*$/) { printf "%4d|%s\n", NR, $0; next }
      match($0, /^[ \t]*/); d = RLENGTH; first = substr($0, d + 1, 1)
      if (d <= ind && first != ")" && first != "#") { on = 0; printf "%4d|<first line after the constructor>\n", NR; next }
      printf "%4d|%s\n", NR, $0
    }' "$2"
  echo "== TEXT_END $1"
}
show base "$B"
show autobot "$A"
echo "== end"
