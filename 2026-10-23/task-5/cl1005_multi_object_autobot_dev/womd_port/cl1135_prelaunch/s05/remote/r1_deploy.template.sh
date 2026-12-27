nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05
df -B1 --output=target,avail /home /mnt/evo
[ -e $D/chain_s05.sh ] && { echo "STOP: exists"; exit 3; }
umask 077 && mkdir $D && cd $D && echo '__B64__' | base64 -d > s05.tar
[ "$(sha256sum s05.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf s05.tar && sha256sum *.py *.sh *.json *.txt
for f in *.sh; do bash -n $f || exit 4; done
tmux new-session -d -s wmo_s05_chain "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $D/chain_s05.sh 2>&1 | tee $D/chain.log"
sleep 20
tmux has-session -t =wmo_s05_chain && echo "session alive"
ps -u thsxw -o pid,ni,lstart,args | grep "cl1135/s05" | grep -v grep | cut -c1-200
cat $D/chain.log
