nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
echo 'Expected 241 public ED25519 key and SHA256 fingerprint from already trusted PC connection'
p=/etc/ssh/ssh_host_ed25519_key.pub
ssh-keygen -E sha256 -lf "$p"
awk '$1=="ssh-ed25519" {print $1, $2}' "$p"
CL1169_SCRIPT
