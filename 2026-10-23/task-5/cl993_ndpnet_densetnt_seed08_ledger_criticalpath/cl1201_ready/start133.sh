set -eu
cd /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_ndp08_133
date -Is; hostname
echo '08580bc56ee1c0d0771c32097f3692f64f8079078fe06e1c1ed504ac2d975e4c  sums133' | sha256sum -c -
nice -n 19 sha256sum --quiet -c sums133
echo "MATCH $(wc -l < sums133)"
test ! -e job.log; test ! -e tmp; test ! -e two; test ! -e p1; test ! -e p2
if tmux has-session -t =cl1201_num133 2>/dev/null; then echo DUPLICATE; exit 1; fi
nvidia-smi --query-gpu=index,name,memory.free --format=csv
df -B1 /mnt/p5plus
date -Is
tmux new-session -d -s cl1201_num133 -c "$PWD" 'set -C; bash numerical133.sh >job.log 2>&1'
sleep 7
tail -12 job.log | cut -c1-260
tmux list-sessions -F '#S' | grep '^cl1201_num133$' || true
date -Is
