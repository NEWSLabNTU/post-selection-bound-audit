nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
D=/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17
chmod -R a-w "$D" && echo RO_OK
echo "== writable entries remaining: $(find "$D" -perm /222 | wc -l)"
ls -ld /mnt/disk1/thsxw/unitraj_av2_v1/backup "$D"
ls -lR "$D" | grep -v '^-.*epoch=0[0-9][0-9]-' | sed -n '1,60p'
for s in 6 7 8; do echo "s2026100$s/checkpoints_all: $(ls $D/s2026100$s/checkpoints_all | wc -l) files, $(du -sb $D/s2026100$s/checkpoints_all | cut -f1) B"; done
du -sb "$D"; df -h /mnt/disk1
cd $D && sha256sum -c SHA256SUMS.txt | grep -c ': OK$'
