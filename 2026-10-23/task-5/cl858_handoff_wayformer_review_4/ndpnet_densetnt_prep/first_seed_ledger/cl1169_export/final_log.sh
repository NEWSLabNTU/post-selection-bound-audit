nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
echo 'Expected exit 0 and three SEED_PASS, export scripts unchanged'
cat export.log
echo EXIT "$(cat export.exit)"
sha256sum code/*.py code/FACTS.tsv trial06.bin VERIFIED.json
cat VERIFIED.json
df -B1 --output=avail .
CL1169_SCRIPT
