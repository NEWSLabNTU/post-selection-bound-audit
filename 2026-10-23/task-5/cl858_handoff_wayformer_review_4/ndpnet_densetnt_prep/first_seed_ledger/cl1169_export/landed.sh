nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
cd /home/thsxw/womd_recv_v1/ndpnet
echo 'Expected LANDED after 3 independent full-file receipts'
date -Is
if test -f LANDED_CL1169.json; then
stat -c '%n %s %y' LANDED_CL1169.json ndpnet_*.bin ndpnet_*.manifest.json
sha256sum LANDED_CL1169.json
cat LANDED_CL1169.json
cat .cl1169/*.ok.json
else
tail -8 .cl1169/assembly.log
tmux -S "$PWD/.cl1169/rx.sock" has-session -t rx1169 && echo ACTIVE
fi
df -B1 --output=avail .
CL1169_SCRIPT
