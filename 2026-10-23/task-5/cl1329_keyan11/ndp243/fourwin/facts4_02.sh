# Research 11, read-only: sources of the two formal entries, the two original launch scripts, receipts, configs of the two zero-amplitude jobs.
set -u
E=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
S8=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
show() { echo "@@@@ FILE $1 $(sha256sum "$1" | cut -c1-64)"; cat "$1"; echo; echo "@@@@ END"; }
show $E/entry/predict_ledger_243_ndpnet.py
echo "@@@@ DIFF 07_progress against 243_ndpnet"; diff $E/entry/predict_ledger_243_ndpnet.py $E/entry/predict_ledger_243_ndpnet_s07_progress.py
show $S8/run_exact.sh
echo "@@@@ DIFF run.sh against run_exact.sh"; diff $S8/run.sh $S8/run_exact.sh
show $E/RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh
show $E/ledger_ndpnet_20261006/receipt.json
show $S8/ledger_ndpnet_20261008/receipt.json
show $S8/exit.txt
echo "@@@@ head of production.log"; head -5 $S8/production.log | cut -c1-600; tail -3 $S8/production.log | cut -c1-900
echo "@@@@ formal 06 job folder"; ls -la $E/runtime/ndp06_formal_20261209; for f in $E/runtime/ndp06_formal_20261209/*; do [ -f "$f" ] && [ $(stat -c %s "$f") -lt 20000 ] && show "$f"; done
show $J/code/config_N1_02.json
show $J/switch_n2_06/config_N2_06.json
echo "@@@@ native_v1 of 08"; ls -la $S8/native_v1 | head -5; readlink -f $S8/native_v1; sha256sum $S8/native_v1/windows.jsonl
date -Is
