nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06
df -B1 --output=target,avail /home /mnt/evo
[ -e $D ] && { echo "STOP: exists"; exit 3; }
umask 077 && mkdir $D && cd $D && echo '__B64__' | base64 -d > s06.tar
[ "$(sha256sum s06.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf s06.tar && sha256sum *.py *.sh *.json *.txt
for f in *.sh; do bash -n $f || exit 4; done
tmux new-session -d -s wmo_s06_a "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $D/chain_a.sh $(cat $D/L1.txt) 2>&1 | tee $D/chain_a.log"
for i in $(seq 1 100); do grep -qE 'chain a end|CHAIN STOP' $D/chain_a.log && break; tmux has-session -t =wmo_s06_a 2>/dev/null || break; sleep 2; done
sleep 1; cat $D/chain_a.log
