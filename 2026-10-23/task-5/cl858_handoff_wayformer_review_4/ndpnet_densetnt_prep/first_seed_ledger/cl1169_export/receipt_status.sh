nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /home/thsxw/womd_recv_v1/ndpnet
echo 'Expected file receipts and tmux active or sealed success'
cat .cl1169/assembly.log
if test -f LANDED_CL1169.json; then cat LANDED_CL1169.json; else echo MARKER_ABSENT; tmux -S "$PWD/.cl1169/rx.sock" has-session -t rx1169 && echo ACTIVE; fi
for f in ndpnet_*.bin .cl1169/*.assembling; do if test -f "$f"; then stat -c '%n %s' "$f"; fi; done
df -B1 --output=avail .
CL1169_SCRIPT
