nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
date -Iseconds
C=/home/thsxw/cl131/formal_s20261006
test -e $C && { echo "STOP: $C exists"; ls -la $C; exit 3; }
mkdir -p $C/ckpt && echo CREATED; ls -la $C
df -B1 /home
echo === end
