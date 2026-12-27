#!/bin/bash
R=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> $R/calls
case "$A" in
 *supervise*) N=$(( $(cat $R/count 2>/dev/null || echo 0) + 1 )); echo $N > $R/count; RC=$(sed -n "${N}p" $R/codes); RC=${RC:-0}
   J=$(echo "$A" | sed 's/.*--job [^ ]*\/\([^ /]*\)\.json .*/\1/'); if [ $RC = 0 ]; then for D in lab/eval_4090_checks_20261212 lab/ledgers_4090_20261212; do mkdir -p $R/$D/$J; echo x > $R/$D/$J/LEDGER.jsonl; done; fi; exit $RC;;
 *count_over*) cat $R/over 2>/dev/null || echo 3;;
 *diag_float64_*) N=$(( $(cat $R/dcount 2>/dev/null || echo 0) + 1 )); echo $N > $R/dcount; RC=$(sed -n "${N}p" $R/dcodes 2>/dev/null); exit ${RC:-0};;
 *judge_k4*) if [ -f $R/k4 ] || [ ! -f "$(echo "$A" | sed 's/.*judge_k4.py \([^ ]*\) .*/\1/;s/K4f.json/K4f.rc/')" ]; then exit 1; fi; echo x > "${A##* }"; exit 0;;
 *full_compare_r2*) exit $(cat $R/full 2>/dev/null || echo 0);;
 *listed_count*) cat $R/listed 2>/dev/null || echo 7 3;;
 *readback_ledger*) exit $(cat $R/rb 2>/dev/null || echo 0);;
 *judge_float64*) exit $(cat $R/judge 2>/dev/null || echo 0);;
esac
exit 0
