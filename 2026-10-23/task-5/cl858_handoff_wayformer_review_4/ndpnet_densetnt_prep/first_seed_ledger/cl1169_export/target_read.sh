nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
echo 'Expect /home >=460000000000 available, target on local mount, no same-name conflict'
base=/home/thsxw/womd_recv_v1
d="$base/ndpnet"
df -B1 --output=source,target,avail "$base"
command -v python3
command -v tmux
if test -L "$d"; then echo SYMLINK; elif test -d "$d"; then echo 'TARGET EXISTS'; ls -la "$d"; else echo 'TARGET ABSENT'; fi
CL1169_SCRIPT
