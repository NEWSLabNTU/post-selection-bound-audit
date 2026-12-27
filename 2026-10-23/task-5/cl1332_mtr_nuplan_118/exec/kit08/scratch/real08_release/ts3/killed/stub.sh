#!/bin/bash
R=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts3/killed
A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> $R/calls
case "$A" in
 *supervise*) J=$(echo "$A" | sed 's/.*--job [^ ]*\/\([^ /]*\)\.json .*/\1/'); case $J in prod_*) D=ledgers_4090_20261212;; *) D=eval_4090_checks_20261212;; esac; mkdir -p $R/lab/$D/$J; echo x > $R/lab/$D/$J/LEDGER.jsonl;;
 *judge_k4*) [ -f $R/k4_no ] && exit 1; echo x > "${A##* }";;
 *count_over*) echo 3;;
 *listed_count*) echo "7 3";;
 *full_compare_r2*) echo '{}' > FULL_formal_vs_certificate_s08.json;;
 *plan_cause*) echo '{}' > PLAN.json; for N in 00 01; do echo '{}' > PART_$N.json; echo "PART_$N $(sha256sum < PART_$N.json | cut -c1-64)"; done > ORDER.txt;;
 *diag_full*) [ -f $R/killed ] && exit 137; O=$(echo "$A" | grep -o 'DIAG64_[^ ]*'); echo '{}' > $O;;
 *merge_cause*) for a in $A; do case $a in *.json) [ -f $a ] || echo '{}' > $a;; esac; done;;
esac
exit 0
