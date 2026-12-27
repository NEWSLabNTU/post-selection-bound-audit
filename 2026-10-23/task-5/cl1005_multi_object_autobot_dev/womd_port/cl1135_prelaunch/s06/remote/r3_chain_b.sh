D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06
nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=target,avail /home /mnt/evo
[ -e $D/chain_b.log ] && { echo "STOP: exists"; exit 3; }
tmux new-session -d -s wmo_s06_b "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $D/chain_b.sh 946aafe9b6be2db7239713ece7a1f91dc8b3d98f61abda6c28d96d7be3b37197 2>&1 | tee $D/chain_b.log"
sleep 45; cut -c1-500 $D/chain_b.log
