set -eu
printf '=== DF ===
'
df -B1 /mnt/evo
printf '=== TOP LS ===
'
ls -la /mnt/evo/thsxw/
printf '=== TOP DU ===
'
for d in /mnt/evo/thsxw/* /mnt/evo/thsxw/.[!.]* /mnt/evo/thsxw/..?*; do
    if [ -d "$d" ]; then du -sb -- "$d"; fi
done
printf '=== H5 LS ===
'
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/
printf '=== H5 DU ===
'
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0002-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0003-autobot-full-r2
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0004-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0005-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0006-autobot-full-r2
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0007-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0008-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0009-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0010-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0011-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0012-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0013-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0014-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0015-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0016-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0017-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0018-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0019-autobot-full
du -sb -- /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0020-autobot-full
printf '=== END ===\n'
