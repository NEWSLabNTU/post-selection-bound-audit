set -euo pipefail
date -Is
test "$(hostname)" = newslab-server-241
N=/home/thsxw/labdrive_home
findmnt -rn -M "$N" -o SOURCE,FSTYPE,TARGET | grep -Fx 'thsxw@140.112.28.100:/home fuse.sshfs /home/thsxw/labdrive_home'
A="$N/mtr_formal/womd_241_20261205/20261006"
K=epoch=040-bc48603ed12b14ec1.ckpt
L=/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261006-a0016/checkpoints
for name in epoch=001-bafbf17cf9b164e91.ckpt "$K"; do
 test -s "$A/$name.replica"
 test -s "$A/$name.replica.tensor_digests.json"
done
test "$(stat -c %s "$A/$K.replica")" = "$(stat -c %s "$L/$K")"
cmp "$A/$K.replica.tensor_digests.json" "$L/$K.tensor_digests.json"
echo 'NAS endpoints visible and terminal receipt identical'
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free --format=csv
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv
cd /home/thsxw/cl1286_mtr06_gpu0
sha256sum EXIT.txt run.log verified_inputs.log
date -Is
