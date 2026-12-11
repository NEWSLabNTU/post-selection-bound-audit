#!/bin/bash
set -eu
umask 077
w=/home/thsxw/cl131/cl770_first_pair_20261007
p="$w/package"
c="$w/compute_input"
first="$w/formal_output"
env=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
python="$env/bin/python3.10"
d="$w/results/tight_wide_01"
mkdir -p "$d"
out="$d/aggregate_01"
mkdir "$out"
base64 -d >"$out/inputs.tar.gz" <<'PAYLOAD'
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
AHgAAA==
PAYLOAD
printf '%s  %s\n' '14af881494e6f612bc824b49f84a08d17161bc74b995f700665649a9dd87608f' "$out/inputs.tar.gz" | sha256sum -c
tar -xzf "$out/inputs.tar.gz" -C "$out"
exec 9<"$first/.operation.lock"
flock -sn 9
rc=0
bwrap --clearenv --setenv TZ Asia/Taipei --setenv PATH /usr/bin:/bin --setenv OPENBLAS_NUM_THREADS 1 \
 --unshare-pid --unshare-net --unshare-ipc --die-with-parent --ro-bind /usr /usr --proc /proc --dev /dev --tmpfs /tmp \
 --symlink usr/bin /bin --symlink usr/lib /lib --symlink usr/lib64 /lib64 --ro-bind "$env" "$env" \
 --ro-bind "$p" "$p" --ro-bind "$c" "$c" --ro-bind "$first" "$first" --bind "$out" "$out" --chdir /tmp \
 "$python" -I -B -X utf8 "$out/run_tight_wide_aggregate.py" "$w" "$out" >"$out/stdout.txt" 2>"$out/stderr.txt" || rc=$?
TZ=Asia/Taipei "$python" -I -B - "$out" "$rc" <<'CLOSE'
from pathlib import Path
from datetime import datetime
import hashlib,json,sys
out=Path(sys.argv[1])
record={"closed_at_utc":datetime.now().astimezone().isoformat(),"status":int(sys.argv[2]),"writers_closed":True}
for n in ("stdout","stderr"):record[n+"_sha256"]=hashlib.sha256((out/(n+".txt")).read_bytes()).hexdigest()
with (out/"closed.json").open("x") as f:json.dump(record,f,sort_keys=True)
print("AGGREGATION_CLOSED",json.dumps(record),hashlib.sha256((out/"closed.json").read_bytes()).hexdigest())
CLOSE
cat "$out/stdout.txt"
cat "$out/stderr.txt" >&2
exit "$rc"
