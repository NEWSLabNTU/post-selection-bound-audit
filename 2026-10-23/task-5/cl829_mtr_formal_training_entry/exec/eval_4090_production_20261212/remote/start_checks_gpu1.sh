nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
APPS=$(nvidia-smi -i GPU-911e7491-9515-5b40-860a-2a3e24c60be8 --query-compute-apps=pid --format=csv,noheader)
echo "GPU1_APPS [$APPS]"
test -z "$APPS"
test ! -e "$P/log/checks_gpu1"
(cd "$P" && sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK)
mkdir -p "$P/log/checks_gpu1"
setsid nohup bash "$P/tools/chain_checks.sh" checks_gpu1 > "$P/log/checks_gpu1/chain.log" 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 75
cat "$P/log/checks_gpu1/chain.log"
tail -n 4 "$P"/log/checks_gpu1/*.out | cut -c1-500
tail -c 600 "$P"/log/checks_gpu1/*.err
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo START_DONE
