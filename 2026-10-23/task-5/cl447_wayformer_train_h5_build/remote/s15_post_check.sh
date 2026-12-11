# CL447 supplement 15: after both removals, the dev H5 product and the frozen files re-hashed, and df; read-only
set -u
nvidia-smi -L
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
date -Iseconds
for d in /mnt/evo/thsxw/cl447_s14_rehearsal /mnt/evo/thsxw/cl447_s13; do if [ -e $d ] || [ -L $d ]; then echo "PRESENT $d"; else echo "ABSENT $d"; fi; done
(cd $T/real/h5/dev-v1-wayformer-full && nice -n 19 ionice -c2 -n7 sha256sum -c $T/real/run/product.sha256)
echo "product rc=$?"
(cd $T/code && sha256sum -c --quiet FROZEN)
echo "frozen rc=$?"
echo "=== df"
df -B1 /mnt/evo
date -Iseconds
