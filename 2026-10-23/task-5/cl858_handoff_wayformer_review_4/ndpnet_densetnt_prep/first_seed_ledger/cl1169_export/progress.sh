nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
echo 'Expected progress or EXIT 0 with EXPORT_PASS'
tail -7 export.log
if test -f export.exit; then
  echo EXIT "$(cat export.exit)"
  if test -f VERIFIED.json; then cat VERIFIED.json; fi
else
  tmux -S "$PWD/tmux.sock" has-session -t export1169 && echo RUNNING
fi
df -B1 --output=avail .
CL1169_SCRIPT
