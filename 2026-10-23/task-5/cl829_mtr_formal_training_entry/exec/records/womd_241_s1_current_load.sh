set -euo pipefail
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
date -Iseconds
if [ -f "$root/s1_minimal/comparisons.jsonl" ]; then
    wc -l "$root/s1_minimal/comparisons.jsonl"
    tail -n 1 "$root/s1_minimal/comparisons.jsonl"
fi
tail -n 2 "$root/s1_minimal_stderr.txt"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
ps -u thsxw -o pid,comm,pcpu --sort=-pcpu | sed -n '1,12p'