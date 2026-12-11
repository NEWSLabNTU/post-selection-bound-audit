nvidia-smi -L
export PYTHONDONTWRITEBYTECODE=1
V=/home/thsxw/cl464/venv310/bin
cd /home/thsxw/cl464
$V/python -m pip install --no-cache-dir --no-deps --no-build-isolation -e /home/thsxw/cl464/src/ScenarioNet 2>&1 | tail -3
$V/python -m pip check 2>&1 | head -20
echo "--- freeze"
$V/python -m pip list --format=freeze --disable-pip-version-check 2>/dev/null > /home/thsxw/cl464/logs/freeze_142.txt; wc -l /home/thsxw/cl464/logs/freeze_142.txt; cat /home/thsxw/cl464/logs/freeze_142.txt
echo "--- torch"
$V/python -B -c '
import torch, sys
print("python", sys.version.split()[0]); print("torch", torch.__version__, "cuda", torch.version.cuda, "cudnn", torch.backends.cudnn.version())
print("available", torch.cuda.is_available(), "count", torch.cuda.device_count()); print("arch_list", torch.cuda.get_arch_list())
for i in range(torch.cuda.device_count()): print(i, torch.cuda.get_device_name(i), torch.cuda.get_device_capability(i), torch.cuda.get_device_properties(i).total_memory)
'
for D in GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe MIG-1f985427-c4d5-5325-8248-9d6294931ce8; do
 echo "--- CUDA_VISIBLE_DEVICES=$D"
 CUDA_VISIBLE_DEVICES=$D $V/python -B -c '
import torch
print("count", torch.cuda.device_count(), torch.cuda.get_device_name(0), torch.cuda.get_device_properties(0).total_memory)
x = torch.randn(4096, 4096, device="cuda"); y = x @ x; torch.cuda.synchronize(); print("matmul ok", float(y.abs().mean()))
print("allow_tf32 matmul", torch.backends.cuda.matmul.allow_tf32, "cudnn", torch.backends.cudnn.allow_tf32, "prec", torch.get_float32_matmul_precision())
'
done
echo "--- both visible"
CUDA_VISIBLE_DEVICES=GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe,MIG-1f985427-c4d5-5325-8248-9d6294931ce8 $V/python -B -c 'import torch; print("count", torch.cuda.device_count(), [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())])'
echo "--- unitraj import"
cd /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch && $V/python -B -c 'import unitraj.models, unitraj.datasets; from unitraj.models.wayformer.wayformer import Wayformer; print("imports ok")' 2>&1 | tail -3
