nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
cd '\home\thsxw\mtr_eval_118_20261212\prod_r1\DEV08_CHECK27_A01\receipts_s08_31A01'
for f in RANK.json B10.json ORDER_INVESTIGATION.json; do echo "HEX 08 $(basename $f) $(xxd -p $f | tr -d '\n')"; done
