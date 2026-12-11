# CL441 pass 2 on 243 (read-only): sizes, file counts, manifest SHAs. No data-file content is opened (no 0.h5 / scene pkl hashing).
B=/mnt/disk1/thsxw/unitraj_av2_v1
X='confirm|seal|truth|womd|waymo'
N='nice -n 19 ionice -c3'
date -Iseconds; hostname
echo "=== nvidia-smi (second reading)"
nvidia-smi --query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
echo "=== /mnt/disk1/thsxw top level (filtered)"
ls -la /mnt/disk1/thsxw | grep -v -i -E "$X"
echo "=== h5_trainorder: per-root files, file_list.pkl SHA"
cd "$B/data/h5_trainorder"
for r in */; do r=${r%/}; echo "--- $r"; ls -la --time-style=+%F_%T "$r"; sha256sum "$r/file_list.pkl" 2>&1; done
$N du -sb "$B/data/h5_trainorder"
echo "=== data/h5 per-dir bytes (names only, not opened)"
for r in "$B"/data/h5/*/; do $N du -sb "$r"; done
echo "=== scenarionet: per-dir bytes and file counts"
cd "$B/data/scenarionet"
for d in */; do d=${d%/}; echo "$d" | grep -q -i -E "$X" && continue; s=$($N du -sb "$d" 2>/dev/null | cut -f1); c=$($N find "$d" -type f 2>/dev/null | wc -l); echo "$d bytes=$s files=$c"; done
echo "--- nuplan_train_dev_v2_full_v0_1 (depth 2 dirs, top files)"
T="$B/data/scenarionet/nuplan_train_dev_v2_full_v0_1"
ls -la --time-style=+%F_%T "$T"
for s in "$T"/*/; do echo "--- $(basename "$s")"; ls -la --time-style=+%F_%T "$s" | head -8; echo "entries: $(ls "$s" | wc -l)"; s2=$($N du -sb "$s" | cut -f1); c2=$($N find "$s" -type f | wc -l); echo "bytes=$s2 files=$c2"; done
echo "--- manifest SHAs (dataset_summary / dataset_mapping) in training scene dirs, depth <= 2"
$N find "$T" "$B/data/scenarionet/train-s02-batch-0001" -maxdepth 2 -type f \( -name 'dataset_summary.pkl' -o -name 'dataset_mapping.pkl' -o -name '*.json' -o -name '*.csv' -o -name '*.txt' -o -name '*.sha256' \) -exec ls -la --time-style=+%F_%T {} \; -exec sha256sum {} \; 2>&1 | head -80
echo "=== raw / extracted / converted nuPlan"
for d in "$B/data/raw/nuplan" "$B/data/extracted/nuplan_v1.1_split_v2" "$B/data/extracted/nuplan_v1.1_split_v2_manifest" "$B/data/converted/nuplan_mini_scenarionet"; do echo "--- $d"; ls -la --time-style=+%F_%T "$d" | grep -v -i -E "$X" | head -20; s=$($N du -sb "$d" 2>/dev/null | cut -f1); c=$($N find "$d" -type f 2>/dev/null | wc -l); echo "bytes=$s files=$c"; done
echo "--- raw/nuplan depth 3 dirs"
find "$B/data/raw/nuplan" -maxdepth 3 -type d | head -40
echo "--- extracted manifest files"
find "$B/data/extracted/nuplan_v1.1_split_v2_manifest" -maxdepth 2 -type f -exec ls -la --time-style=+%F_%T {} \; -exec sha256sum {} \; | head -40
echo "=== Wayformer sources in the training isolation copy"
I="$B/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
ls -la "$I" | head
find "$I" \( -path '*wayformer*' -o -name base_dataset.py -o -name autobot.py \) -type f -name '*.py' -o \( -path '*wayformer*' -name '*.yaml' \) 2>/dev/null | sort | while read f; do sha256sum "$f"; done
echo "=== end"; date -Iseconds
