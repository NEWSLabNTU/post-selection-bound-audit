nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
echo 'Expected originals and relay export intact after delivery'
stat -c '%n %s' ndpnet_*.bin ndpnet_*.manifest.json
tail -1 pack.log
cat pack.exit
df -B1 --output=avail .
CL1169_SCRIPT
