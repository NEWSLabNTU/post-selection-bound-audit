nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
date -Iseconds
P=/mnt/disk1/thsxw/unitraj_av2_v1
echo "=== H5 stat (size mtime name), 20 roots"
cd $P/data/h5_trainorder && stat -c '%s %Y %n' */0.h5
echo "=== env/source SHAs as the seed-2 payload binds them, on 243 paths"
E=$(cat <<'SUMS'
@@SUMS@@
SUMS
)
echo "$E" | sha256sum -c - 2>&1 | grep -v ': OK$'; echo "env_check: $(echo "$E" | sha256sum -c - 2>/dev/null | grep -c ': OK$') OK of $(wc -l < /dev/shm/cl417_env_expected.$$)"
ls -ld $P/repos/MetaDrive $P/repos/ScenarioNet
echo "=== formal frozen manifest + addendum on 243"
sha256sum $P/code/task_CL107_formal_v3/frozen/* 
echo "=== arm inputs as built"
for a in mx my; do echo "-- $a"; ls -la /mnt/disk1/thsxw/cl417_exposure/$a/inputs/data/h5_trainorder/train-s02-batch-0001-autobot-full; (cd /mnt/disk1/thsxw/cl417_exposure/$a/inputs/data/h5_trainorder && sha256sum */file_list.pkl | sha256sum); sha256sum /mnt/disk1/thsxw/cl417_exposure/$a/inputs/frozen/frozen_h_manifest.jsonl; find /mnt/disk1/thsxw/cl417_exposure/$a/inputs -type l | wc -l; done
