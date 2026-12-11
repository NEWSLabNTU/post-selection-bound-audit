# CL417 supplement 09 section 3.1 recon: file layouts and first lines only, before the checker is frozen. Read-only; compares nothing.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds
export LC_ALL=C
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
C2=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
R2=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
echo "=== deploy layouts (bytes path)"
find $X/code -printf '%y %s %P\n' | sort -k3
echo "--- seed 2"
find $C2 -printf '%y %s %P\n' | sort -k3
echo "=== run layouts"
find $X/runtime -maxdepth 4 -not -name '*.ckpt' -printf '%y %s %P\n' | sort -k3
echo "--- seed 2"
find $R2 -maxdepth 3 -not -name '*.ckpt' -printf '%y %s %P\n' | sort -k3
echo "=== first lines"
SM=$(find $X/runtime -name sample_manifest.jsonl | head -n 1)
echo "run manifest:    $(head -n 1 "$SM")"
echo "frozen manifest: $(head -n 1 $X/code/frozen/frozen_h_manifest.jsonl)"
for r in "$X/runtime" "$R2"; do
  for f in $(find $r -name run_events.jsonl); do
    echo "--- event kinds $f"
    grep -oE '"kind": ?"[a-z_]+"' "$f" | sort | uniq -c
  done
  for f in $(find $r -name run_record.json); do
    echo "--- top keys $f"
    grep -E '^ "[a-z_0-9]+"' "$f" | cut -c1-70
  done
done
echo "=== host facts"
echo "btime=$(sed -n 's/^btime //p' /proc/stat) clk_tck=$(getconf CLK_TCK) memavail=$(sed -n 's/^MemAvailable: *//p' /proc/meminfo)"
echo "=== end"
