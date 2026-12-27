nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135
df -BG /home /mnt/evo | tail -2
[ -e $D ] && { echo "STOP: exists"; exit 3; }
mkdir -m 700 $D && cd $D && echo '__B64__' | base64 -d > deploy_cl1135.tar
[ "$(sha256sum deploy_cl1135.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy_cl1135.tar && sha256sum *
for f in launch_formal.sh launch_rehearsal.sh chain_cl1135.sh; do bash -n $f || exit 4; done
tmux new-session -d -s wmo_cl1135_chain "env -i HOME=$HOME USER=$(id -un) LOGNAME=$(id -un) TERM=screen PATH=/usr/bin:/bin bash $D/chain_cl1135.sh 2>&1 | tee $D/chain.log"
sleep 45
tmux has-session -t =wmo_cl1135_chain && echo "session alive"; ps -u thsxw -o pid,ni,lstart,args | grep "cl1135/" | grep -v grep | cut -c1-220
cat $D/chain.log; cut -c1-600 $D/pre_b.log
