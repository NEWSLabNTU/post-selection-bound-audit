# CL514 section 3, check 3.1b, first step: are the two files there, and which branch did each entry take.
# Plain shell, no inline program (rule 10).  Read-only: file reads use noatime, nothing is written.
#
# Expected by the ruling, written before the run: the same key set, and 0 tensors that differ in shape, dtype or any element.
# That needs both files.  Known before the run: train_entry.py:845 saves the file only for flow "segment", and the 21:07 layout
# listing (ssh_log 1663) shows it in neither run directory.
#   rc 4  NOT_COMPARED  at least one file is absent: report which, and the branch; nothing is used in its place.  This is no pass.
#   rc 11 PRESENT       both files exist although a train flow cannot write them: stop and report before any comparison.
#   rc 20 ERROR         anything else: stop and report.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,utilization.gpu --format=csv,noheader || { echo "RESULT ERROR nvidia-smi"; exit 20; }
set -o pipefail
export LC_ALL=C
echo "start=$(date -Iseconds)"
NAME=initial_model_state.pt
ENTRY_SHA=a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592
absent=
present=

rd() { dd if="$1" iflag=noatime bs=1M status=none; }
err() { echo "RESULT ERROR $*"; exit 20; }

one() {
  tag=$1
  code=$2
  run=$3
  echo "run=$tag dir=$run"
  if ! { [ -d "$run" ] && [ -r "$run" ] && [ -x "$run" ]; }; then err "$tag run directory unreadable"; fi
  got=$(rd "$code/train_entry.py" | sha256sum | cut -c1-64) || err "$tag entry unreadable"
  [ "$got" = "$ENTRY_SHA" ] || err "$tag entry sha $got"
  echo "  entry_sha256=$got"
  rec=$(rd "$run/run_record.json") || err "$tag run record unreadable"
  mode=$(printf '%s\n' "$rec" | sed -n 's/^ "mode": "\([a-z_]*\)",*$/\1/p')
  sub=$(printf '%s\n' "$rec" | sed -n 's/^ "test_submode": \([^,]*\),*$/\1/p')
  [ -n "$mode" ] && [ -n "$sub" ] || err "$tag record has no mode"
  echo "  recorded_mode=$mode recorded_test_submode=$sub"
  echo "  recorded_argv:"
  printf '%s\n' "$rec" | sed -n '/^ "argv": \[/,/^ \]/p' | sed 's/^/    /'
  for n in 931 845 846 848 851 853; do
    echo "  train_entry.py:$n | $(rd "$code/train_entry.py" | sed -n "${n}p")" || err "$tag source line"
  done
  for n in 35 616 617; do
    echo "  entry_config.py:$n | $(rd "$code/entry_config.py" | sed -n "${n}p")" || err "$tag config line"
  done
  echo "  entry_config_sha256=$(rd "$code/entry_config.py" | sha256sum | cut -c1-64)"
  if [ "$mode" = test ]; then flow=$sub; else flow=$mode; fi
  if [ "$flow" = segment ]; then taken=yes; else taken=no; fi
  echo "  flow=$flow branch_845_taken=$taken (from run_record and train_entry.py:931)"
  out=$(stat -c '%F %s' "$run/$NAME" 2>&1)
  src=$?
  if [ "$src" -eq 0 ]; then
    echo "  $NAME PRESENT $out"
    present="$present $tag"
  else
    case $out in
      *"No such file or directory"*) echo "  $NAME ABSENT"; absent="$absent $tag";;
      *) err "$tag stat: $out";;
    esac
  fi
}

one mx_v2 /home/thsxw/cl417_exposure/mx_r2/code /home/thsxw/cl417_exposure/mx_r2/runtime/cl417-mx-s20261007-v2/runs/419f3d89d8a64662975b40c5c7da31c9
one seed2 /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007 /home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/runs/32f9d9371c094e85893cb4d83f001c13
echo "end=$(date -Iseconds)"
if [ -n "$absent" ]; then
  echo "RESULT NOT_COMPARED absent=[$absent ] present=[$present ] keys_compared=0 tensors_compared=0"
  exit 4
fi
echo "RESULT PRESENT present=[$present ] keys_compared=0 tensors_compared=0"
exit 11
