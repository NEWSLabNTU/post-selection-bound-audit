nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: completion receipt path and pace of DenseTNT 08; files of the noise package; shard layout of one stored window
date -Is
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
cat $D/dense08_handoff_20261212/handoff118_real.json; echo
tail -n 12 $D/formal_20261008_gpu0/formal_20261008.log | cut -c1-260
ls -la --time-style=full-iso $D/formal_20261008_gpu0/formal_20261008 | cut -c1-170 | tail -16
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
ls -la $P/noise_r1 $P/noise_r1/jobs; cat $P/SUMS.sha256 | head -40
ls $P/payload $P/log/checks_gpu1/cmp
cat $P/log/checks_gpu1/cmp/K7.out | cut -c1-1500
uname -r; python3 --version; free -g | sed -n 2p; nproc; uptime
