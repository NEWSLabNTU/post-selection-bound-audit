nvidia-smi
# Start the seed-08 chain (second MIG acceptance, then training) in its own tmux server.  Touches nothing of seed 07.
set -eu
R=/tmp3/thsxw_mtr_formal
C=$R/mtr08_chain_r2
A=$R/mig08_acceptance_20261213
K=$R/control/cl829-mtr-nuplan-s20261008
date -Is
sha256sum -c - <<S
c3c1bdaf2e89021d6a7ebcbf83eda666a2ebcac0d3139b0df85ac5596b2c2c26  $C/chain_mtr.py
dd6eae4c8c43dc60f3c5c98cc53a08b20dd973d11b9aa3dab4379715a768b738  $A/tools/accept_mig08.py
775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc  $K/MTR_NUPLAN_S20261008_CANDIDATE.json
89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded  $K/launch_08_a0001.py
93203d8a65e003a0955d91dc11f3d13c90e42fe8317069c7aef2b9406e4fa654  $K/RELEASE_S08.json
S
(cd $A && sha256sum -c --quiet SUMS.sha256 && echo ACCEPT_TREE_OK)
test ! -e $C/state_08
test ! -e $A/state
test ! -e $R/mtr0708_chain/state_08/launch_called
test ! -e $R/runs/cl829-mtr-nuplan-s20261008-a0001
if pgrep -af "chain_mtr.py --seed 8"; then echo OLD_CHAIN08_STILL_RUNNING; exit 5; fi
command -v tmux
tmux -L mtr08r2 new-session -d -s mtr08_chain_r2 "exec /usr/bin/python3 -I -S -B $C/chain_mtr.py --seed 8 --mode real > $C/chain_08.out 2> $C/chain_08.err < /dev/null"
sleep 75
tmux -L mtr08r2 ls
echo "== chain"; cut -c1-500 $C/state_08/chain.log; cat $C/chain_08.err
echo "== acceptance"; cut -c1-400 $A/state/accept.log 2>/dev/null || echo not_started
pgrep -af "chain_mtr.py --seed|accept_mig08.py"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
date -Is
echo ARM_08_R2_DONE
