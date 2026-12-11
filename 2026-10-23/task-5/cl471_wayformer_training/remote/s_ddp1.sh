nvidia-smi -L >/dev/null
p=65123
grep -q "torch.cuda.nccl" /proc/$p/cmdline && kill -TERM "$p"
sleep 2; test -d /proc/$p && echo alive || echo gone
timeout 120 /home/thsxw/cl464/venv310/bin/python -c "import torch, pytorch_lightning as pl; print(pl.__version__, torch.__version__); import torch.distributed as d; print(\"nccl avail\", d.is_nccl_available())"; echo rc=$?
