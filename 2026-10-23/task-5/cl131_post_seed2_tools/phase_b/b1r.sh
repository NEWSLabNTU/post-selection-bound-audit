nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv
date -Iseconds
P=/mnt/disk1/thsxw/unitraj_av2_v1
D=$P/runtime/task_CL131_probe
cd $D || exit 3
test -e cache && { echo "STOP: cache exists"; exit 3; }
echo "deploy_sha=$(sha256sum deploy.tar | cut -c1-64) want=db06c3295d2d55e0a9e209c6d8eb5380eaf11b7c3af289869e434e53edc86064"
stat -c '%s %Y' $P/data/h5/dev-v1-autobot-full/0.h5
nice -n 19 ionice -c2 -n7 $P/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl131.cache_build --out cache --split dev   --window-list $P/code/task_CL75_h5_serial_v4/inputs/dev_targets_ego.csv.gz   --scene-manifest $P/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json   --provenance $P/data/h5/dev-v1-autobot-full/provenance.jsonl --h5 $P/data/h5/dev-v1-autobot-full/0.h5   --read-config $P/code/task_D_batch6_recovery_v0_5/inputs/by_sha/c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103/autobot_read_config.json   --unitraj-root $P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch   --provenance-base-dataset $P/code/task_CL75_h5_serial_v4/base_dataset_provenance.py --windows probe_windows.txt < /dev/null > b1.log 2>&1
echo rc=$?
grep -v "^Warning: object type" b1.log | tail -40
stat -c '%s %Y' $P/data/h5/dev-v1-autobot-full/0.h5
du -sb cache; wc -l < cache/WINDOWS.jsonl
date -Iseconds
echo === end
