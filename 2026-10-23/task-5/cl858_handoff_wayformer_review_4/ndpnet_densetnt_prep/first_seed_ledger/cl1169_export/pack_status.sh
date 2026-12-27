nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
echo 'Expected all source digests to match and PACK_PASS with zero exit when complete'
cat pack.log
if test -f pack.exit; then echo EXIT "$(cat pack.exit)"; else echo PENDING; fi
df -B1 --output=avail .
CL1169_SCRIPT
