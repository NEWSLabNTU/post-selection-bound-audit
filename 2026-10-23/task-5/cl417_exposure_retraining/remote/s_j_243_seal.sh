nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
B=/mnt/disk1/thsxw/cl417_exposure
for a in mx my; do
  ( cd $B/$a/inputs && find . -type f | sort | xargs sha256sum > $B/p1/SEAL_${a}_inputs.sha256 && find . -type l | sort | while read l; do echo "$(readlink "$l") $l"; done > $B/p1/SEAL_${a}_symlinks.txt )
  chmod -R a-w $B/$a/inputs
  echo "$a files=$(wc -l < $B/p1/SEAL_${a}_inputs.sha256) links=$(wc -l < $B/p1/SEAL_${a}_symlinks.txt) writable_left=$(find $B/$a/inputs -perm /222 -not -type l | wc -l)"
done
chmod 0444 $B/p1/SEAL_*; sha256sum $B/p1/SEAL_* $B/p1/P1_P2_RESULT.json $B/p1/SAMPLE_PROVENANCE_INDEX.tsv.gz
echo "=== P7"
du -sb $B $B/mx/inputs $B/my/inputs $B/p1 2>/dev/null
df -B1 /mnt/disk1 /home | tail -2
findmnt -T /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder -o TARGET,OPTIONS
stat -c '%A %U %n' /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5 /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full/file_list.pkl
echo "=== P6 recheck after list building"
(cd /mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17 && sha256sum -c SHA256SUMS.txt | grep -c ': OK$'); echo "writable_under_backup=$(find /mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17 -perm /222 | wc -l)"
(cd /mnt/disk1/thsxw/unitraj_av2_v1/data/h5_trainorder && sha256sum */file_list.pkl | sha256sum)
