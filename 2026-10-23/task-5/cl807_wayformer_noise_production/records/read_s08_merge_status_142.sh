#!/usr/bin/env bash
# CL807 seed 08: read-only status of the merge + S5 job (start_s08_merge_s5_142.sh). Writes nothing.
set -u
root='/tmp3/thsxw_wf/cl807/s08_gates_r1'
t="$root/launch/merge"
echo "=== date"; date -Iseconds
echo "=== job"; ps -u thsxw -o pid,ppid,stat,etimes,rss,args | grep -F -e 'cl807_s08_merge' -e 'cpu-merge' -e 's5_compare' | grep -v -F 'grep' | cut -c1-220
for f in pid.txt merge.start merge.exit merge.end s5.exit s5.end failed_step.txt; do
    printf '=== %s: %s\n' "$f" "$(cat "$t/$f" 2>/dev/null || echo absent)"
done
echo "=== merge.stdout (tail)"; tail -n 12 "$t/merge.stdout" 2>/dev/null | cut -c1-400
echo "=== merge.stderr (tail)"; tail -n 12 "$t/merge.stderr" 2>/dev/null | grep -v -F 'UserWarning' | grep -v -F 'torch.as_tensor' | cut -c1-400
echo "=== s5.stdout"; cat "$t/s5.stdout" 2>/dev/null | cut -c1-700
echo "=== s5.stderr"; tail -n 20 "$t/s5.stderr" 2>/dev/null | cut -c1-400
echo "=== records"; ls -l --time-style=+%H:%M:%S "$root/records" 2>/dev/null | cut -c1-200
if [ -e "$t/s5.exit" ]; then
    echo "=== sha256 of the 18 receipts and the training reading"
    (cd "$root/records" && sha256sum rehearsal_*.json production_*.json cpu_training_measured.json 2>/dev/null)
    echo "=== cpu_training_measured.json"; cat "$root/records/cpu_training_measured.json" 2>/dev/null
fi
echo "=== MIG"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
