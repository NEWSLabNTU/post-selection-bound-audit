nvidia-smi -i GPU-911e7491-9515-5b40-860a-2a3e24c60be8 --query-gpu=uuid --format=csv,noheader | grep -Fx GPU-911e7491-9515-5b40-860a-2a3e24c60be8 >/dev/null || exit 2
set -euo pipefail
umask 077
cd /home/thsxw/mtr_eval_118_20261212/prod_r1
printf '%s  %s\n' 4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95 /home/thsxw/mtr_eval_118_20261212/prod_r1/tools/CASE07_4f9c5584420ee08b.pyz | sha256sum -c --status -
exec /home/thsxw/cl820/cl823/venv/bin/python -I -B /home/thsxw/mtr_eval_118_20261212/prod_r1/tools/CASE07_4f9c5584420ee08b.pyz 4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95 MT07NU118_20261222_A01 4be8622918b785073b5d5c4c6e38ca20a7997949f3b60ad0272d484a0737a3b5 6 0
