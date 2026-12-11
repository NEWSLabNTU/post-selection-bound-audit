# CL441 pass 2 on 139 (read-only): sizes, manifest SHAs, scene presence. No data-file content is opened.
B=/mnt/wd/thsxw/unitraj_av2_v1
X='confirm|seal|truth|womd|waymo'
N='nice -n 19 ionice -c3'
date -Iseconds; hostname
echo "=== nvidia-smi (second reading)"
nvidia-smi --query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv
echo "=== /mnt/wd/thsxw and /home/thsxw top level (filtered)"
ls -la /mnt/wd/thsxw | grep -v -i -E "$X"
ls -la /home/thsxw | grep -v -E ' \.' | grep -v -i -E "$X"
echo "=== h5_trainorder: per-root files, file_list.pkl SHA"
cd "$B/data/h5_trainorder"
for r in */; do r=${r%/}; echo "--- $r"; ls -la --time-style=+%F_%T "$r"; sha256sum "$r/file_list.pkl" 2>&1; done
$N du -sb "$B/data/h5_trainorder"
echo "=== code / isolation / repos"
ls -la "$B/code" "$B/isolation" "$B/repos" 2>&1 | grep -v -i -E "$X"
echo "=== Wayformer sources in the training isolation copy"
I="$B/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
ls -la "$I" | head
find "$I" \( -path '*wayformer*' -o -name base_dataset.py -o -name autobot.py \) -type f -name '*.py' -o \( -path '*wayformer*' -name '*.yaml' \) 2>/dev/null | sort | while read f; do sha256sum "$f"; done
echo "=== any ScenarioNet / nuPlan / NAVSIM scene dirs on this host (names only, maxdepth 5, pruned)"
for r in /mnt/wd /home; do $N find "$r" -maxdepth 5 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' -o -name '.*' \) -prune -o -type d \( -iname '*scenarionet*' -o -iname '*nuplan*' -o -iname '*navsim*' \) -print 2>/dev/null | head -30; done
echo "--- dataset_summary.pkl files under thsxw dirs"
$N find /mnt/wd/thsxw /home/thsxw -maxdepth 7 \( -iname '*confirm*' -o -iname '*seal*' -o -iname '*truth*' -o -iname '*womd*' -o -iname '*waymo*' \) -prune -o -name dataset_summary.pkl -print 2>/dev/null | head
echo "=== end"; date -Iseconds
