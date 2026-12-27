nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
date -Is
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
d=/home/thsxw/womd_recv_v1/reader_check/cl1257_main
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
base=/home/thsxw/womd_recv_v1
hist=/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl
df -B1 "$base"
test "$(realpath -m "$d")" = "$d"
mkdir "$d"
cd "$d"
tmux -S "$d/pre.sock" -f /dev/null new-session -d -s pre -c "$d" nice -n 19 ionice -c3 bash --noprofile --norc -c 'umask 077
exec > pre.log 2>&1
set -eu -o pipefail
trap '\''echo $? > pre.exit'\'' EXIT
date -Is
while read -r pin path; do
 test -f "$path"
 actual=$(sha256sum "$path")
 actual=${actual%% *}
 echo "$path $pin $actual"
 test "$pin" = "$actual"
done <<'\''SHA'\''
181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90 /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl
cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl
74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855 /mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl
72656ee18b4c838f659a2503f18e63404c3bb43438dbd284002e74d8d19f83a7 /home/thsxw/womd_recv_v1/ndpnet/LANDED_CL1169.json
dba78e15b51446e5da3f1a89c3dc1a013fd140533bc0717fe0ab466a1d1aff57 /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.manifest.json
89c3c2cfd1d725495b3bbdce3747b7083dbd7fafb5fc7c846d7354e39e2b3caf /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261006.bin
fd53aab65d27508f152a7b52e1e860c2f3d257dee367757afb59d735e5bb95fa /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.manifest.json
a48ee2c02e166a7daa26876e678c9db7d7578b857376cfd0939ad60a2a4d8760 /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261007.bin
a78ea3a474628536d406ff2d975338e3c2dc073db5d4da7ac1dd3318f2d26fe0 /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.manifest.json
0e76de3ec68590807d1bd35f3cd3c59646f3dd4df3a2b525e719ce3d8bef71ca /home/thsxw/womd_recv_v1/ndpnet/ndpnet_20261008.bin
10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006 /home/thsxw/womd_recv_v1/densetnt/LANDED_CL1156.json
79538bd1869eb7fa01268d4427a78b322e4f5ec3483347a47218aaa5146af108 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_manifest.json
431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_source_receipt.json
d29e8ef8a5decd55e1944cbf7f6c34345a67b8a29173d13c04f35b81b812e1b3 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_verify.json
74896da8cde348ae4663c9895aef625a971a239b5c71866768e0be137912b44b /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_windows.jsonl
0b6793ba148d5e2427f713808c79aa84b73b4925d79c6be031c4ccbd14a7677d /home/thsxw/womd_recv_v1/densetnt/densetnt_20261006_first30.bin
66573216085ea0fd1d47f5dac4df583abd6edc836326fd75feddc133b931bb73 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_manifest.json
a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_source_receipt.json
f90d39cd5e30f583b230aca7f4b782258540eb2a6e4069e35c99e6d50a375f47 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_verify.json
e675ae42d8f0ed5ff9b1622d0427b510baa9c7612cd330f84abeac0bc6c6f991 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_windows.jsonl
35759b9cf8cd0a778278e41904bc58745686f57100cd3c38b45c2b6dced64f52 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261007_first30.bin
c344e6429a544cda619da775b56c9b8334b604e688856c06c55a21c331b82bb5 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_manifest.json
7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_source_receipt.json
6692408493901cdc380bd2f0b7f911315848b6062bdee3f0a1fae08c99a7afd3 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_verify.json
c8bea17dc5c9c65b7d45f3b2a18383eb354c4584c5f37f0d5fb0a0ae579d2a1f /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_windows.jsonl
64e08baca44f15a277f37473fde84d9ed116755d5fbf7fbc5a95fdfec32c40e9 /home/thsxw/womd_recv_v1/densetnt/densetnt_20261008_first30.bin
SHA
echo PASS_INVENTORY
date -Is
'
sleep 2
tail -n 3 pre.log
if test -e pre.exit; then cat pre.exit; fi
