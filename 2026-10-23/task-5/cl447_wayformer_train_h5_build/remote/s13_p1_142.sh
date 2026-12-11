# CL447 supplement 13: read-only survey of 142 (names, df, reference product stat)
nvidia-smi -L
date -Iseconds; uptime; free -b | head -2; df -B1 /tmp3 | tail -1
find /tmp3/thsxw_wf -maxdepth 3 -path /tmp3/thsxw_wf/cl447_b142 -prune -o -iname '*dev*wayformer*' -print -o -iname '*wayformer*dev*' -print
ls -l /tmp3/thsxw_wf/data/train-s02-batch-0001-wayformer-full-a2
ls /tmp3/thsxw_wf/data
which zstd
/home/thsxw/cl464/venv310/bin/python -B -c "import numpy,h5py;print(numpy.__version__,h5py.__version__)"
