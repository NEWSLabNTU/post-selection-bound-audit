# CL548 package, step table (note 02 A.1): what the formal entry really wrote in two 300-step runs, for the budget of a 150-epoch run.
# Read-only: sizes and line counts of named run directories of this task's own gate and test runs; no file's content is printed.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
one() {  # root, run id
  local d f
  for d in "$1" "$1/checkpoints" "$1/runs/$2"; do
    for f in "$d"/*; do
      [ -f "$f" ] || continue
      case "$f" in
        *.jsonl) echo "SIZE $(stat -c '%s %b' "$f") lines=$(wc -l < "$f") maxline=$(wc -L < "$f") $f" ;;
        *) echo "SIZE $(stat -c '%s %b' "$f") lines=- maxline=- $f" ;;
      esac
    done
    echo "LISTED $d"
  done
}
one /tmp3/thsxw_wf/gates/gate2b_s1_pin 37d63a0df6e241379bea5c473c80aa8c
one /tmp3/thsxw_wf/ddptest/ddpt_single2_s20261006 63f25f29881943ad8ad7f84fec409349
echo END_BUDGET_SIZES
