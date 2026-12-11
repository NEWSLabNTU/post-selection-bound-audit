nvidia-smi --query-gpu=index,memory.used,memory.total --format=csv,noheader
date -Iseconds
SRC=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/checkpoints/epoch=048-b32f9d9371c094e85.ckpt
WANT=58d964f49dfe18e341c3e726fbad50b097d5a3757ef0a8299611b9065f3cdf04
C=/home/thsxw/cl131
test -e $C && { echo "STOP: $C exists"; exit 3; }
mkdir -p $C/ckpt
cp -p "$SRC" $C/ckpt/ < /dev/null
got=$(sha256sum $C/ckpt/epoch=048-b32f9d9371c094e85.ckpt | cut -c1-64)
echo "copy_sha=$got want=$WANT"
[ "$got" = "$WANT" ] && echo SHA_OK || { echo SHA_MISMATCH; rm -f /home/thsxw/cl131/ckpt/epoch=048-b32f9d9371c094e85.ckpt; }
ls -la $C/ckpt
echo === end
