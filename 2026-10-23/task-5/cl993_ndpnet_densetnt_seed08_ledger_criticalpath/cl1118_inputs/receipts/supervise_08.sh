#!/bin/bash
set +e
bash /var/tmp/thsxw_dense08_root_20261211/run_ledger_08_root.sh densetnt 20261008 cuda:0
rc=$?
printf '%s\n' "$rc" > /var/tmp/thsxw_dense08_root_20261211/runtime/full_densetnt_20261008/exit_code.txt
date -Is > /var/tmp/thsxw_dense08_root_20261211/runtime/full_densetnt_20261008/finished_at.txt
exit "$rc"
