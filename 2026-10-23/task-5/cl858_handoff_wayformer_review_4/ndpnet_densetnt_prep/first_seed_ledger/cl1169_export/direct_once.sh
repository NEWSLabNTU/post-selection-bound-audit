nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
echo 'Expected if direct route already usable: SSH true exits 0 without any prompts, trust or configuration changes'
set +e
ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ClearAllForwardings=yes -o ForwardAgent=no -o ForwardX11=no -o ConnectTimeout=15 -o ConnectionAttempts=1 -o NumberOfPasswordPrompts=0 thsxw@10.4.42.241 true </dev/null
rc=$?
echo DIRECT_243_TO_241_EXIT "$rc"
date -Is
exit "$rc"
CL1169_SCRIPT
