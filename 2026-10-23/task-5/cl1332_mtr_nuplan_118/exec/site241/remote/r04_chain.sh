nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W/chain
test ! -e run_chain.sh
cat > run_chain.sh <<'EOF_R'
W=/home/thsxw/cl829_mtr_scoring/site_20261225
A=/home/thsxw/cl829_mtr_apply/run_04/pack/code
J=/home/thsxw/cl829_mtr_label_join/run_01/pack/code
BF=/home/thsxw/cl829_mtr_policy/blindfit_r3/code
P=/home/thsxw/cl829_mtr_policy/mtr_nuplan_policy31_rehearsal_r1/fake_real_outputs/fits/own_base
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
date -Is
$PY -B tools/make_world_dev.py $A $BF $P de1377a76d569c9e1ba7287c0fc21a3802eb99ad06bf65cf2723f65c542d66f3 $W/r3/bundle_s06/candidate_01 /home/thsxw/cl829_mtr_scoring/ledgers_20261225 $W/chain/world && $PY -B tools/check_dev_chain.py $A $J $W/chain/join_r2 $W/chain/world
echo "CHAIN_RC $?"
date -Is
echo CHAIN_END
EOF_R
setsid nohup taskset -c 0-7 nice -n 19 bash run_chain.sh > chain.log 2>&1 < /dev/null &
echo "PID $!"
sleep 40
cut -c1-400 chain.log
echo R04_END
