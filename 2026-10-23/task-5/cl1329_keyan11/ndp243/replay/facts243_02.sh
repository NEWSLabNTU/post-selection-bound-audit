# 243, READ-ONLY, research 11. The configs the two original jobs really loaded (17e7cb30 and 90931def), and whether the
# interpreter folder, the sources, the entry folder or the machine changed since those jobs. Writes nothing, no card use.
nvidia-smi --query-gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu --format=csv,noheader
date -Is; uptime -s; cat /proc/driver/nvidia/version | head -1
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
P=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
ls -la $J/switch_n2_06 $J/code
find $J/switch_n2_06 -maxdepth 2 -type f -name "*.json" -exec sha256sum {} +
echo "#### N1: bound config_N1.json against the loaded config_N1_02.json"
diff $J/code/config_N1.json $J/code/config_N1_02.json
echo "#### N2: config_N2.json against the loaded one"
for f in $(find $J/switch_n2_06 -maxdepth 2 -type f -name "*.json"); do echo "== $f"; diff $J/code/config_N2.json $f; done
echo "#### files changed after 2026-12-14 13:45 (start of the N1 job)"
for d in $P/venv $P/sources $P/entry $P/native_v1 $P/ledger_ndpnet_20261006 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/weights $J/code $J/shards $J/s0; do
  echo "$d files $(find $d/ -type f | wc -l) changed $(find $d/ -type f -newermt '2026-12-14 13:45' | wc -l)"; done
ls -la $P/ledger_ndpnet_20261006 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights/20261006 /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211/weights
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 $P/venv/bin/python -I -B - <<'PY'
import torch, numpy
print('torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version(), 'numpy', numpy.__version__, 'deterministic', torch.are_deterministic_algorithms_enabled(), torch.backends.cudnn.deterministic, torch.backends.cudnn.benchmark)
PY
tmux -V; date -Is
