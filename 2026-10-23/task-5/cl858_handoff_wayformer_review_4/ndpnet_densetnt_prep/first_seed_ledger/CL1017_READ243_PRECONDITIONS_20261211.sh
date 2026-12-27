#!/bin/bash
set -eu
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Is
p=/mnt/disk1/thsxw
w="$p/ndpnet_densetnt_evalprep_20261203"
o="$p/ndpnet_densetnt_evalprep_20261203_s08_20261211"
i="$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210/native_v1"
findmnt -T "$p" -n -o SOURCE,TARGET,FSTYPE
df -B1 --output=avail "$p"
du -s -B1 "$w/ledger_ndpnet_20261006"
for x in "$o" "$o/ledger_ndpnet_20261008"; do if test -e "$x"; then printf 'EXISTS %s\n' "$x"; else printf 'ABSENT %s\n' "$x"; fi; done
ps -u "$(id -un)" -o pid,args | grep '[p]redict_ledger_243_ndpnet_s07_progress.py' || true
ls -ld "$i"
ls -al "$i" | head -n 20
sha256sum "$i/windows.jsonl" "$w/entry/predict_ledger_243_ndpnet_s07_progress.py" "$w/entry/shared_actions.py" "$w/entry/readback_ledger.py"
