nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
echo 'Expected route A iff key exists and BatchMode true returns zero, otherwise route B'
if test -f "$HOME/.ssh/id_nas_cl1169"; then
  set +e
  ssh -i ~/.ssh/id_nas_cl1169 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ClearAllForwardings=yes -o ConnectTimeout=20 thsxw@140.112.28.100 true </dev/null
  rc=$?
  echo KEY_EXIT "$rc"
  if test "$rc" -eq 0; then echo ROUTE_A; else echo ROUTE_B; fi
else
  echo KEY_ABSENT
  echo ROUTE_B
fi
date -Is
CL1169_SCRIPT
