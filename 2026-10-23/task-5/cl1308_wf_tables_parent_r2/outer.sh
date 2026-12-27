#!/bin/bash
# Future authenticated persistent shell. No environment-based approval and no retry.
set -eu
umask 077
ulimit -c 0
test "$#" = 2
[[ "$1" =~ ^[0-9a-f]{64}$ && "$2" =~ ^[0-9a-f]{64}$ ]]
cd /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_entry
test "$(sha256sum FILES.json | cut -d' ' -f1)" = "$1"
test "$(sha256sum ../wft_tables_cl1308_inbox_a01/ACTIVE.json | cut -d' ' -f1)" = "$2"
test ! -e ../wft_tables_cl1308_control_a01
test ! -e ../wft_tables_cl1308_a01
export CUDA_VISIBLE_DEVICES=''
start=$(date -u +%Y-%m-%dT%H:%M:%S.%6NZ)
/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_entry/supervisor.py "$1" "$2" </dev/null >/dev/null 2>&1 &
pid=$!
rc=0
wait "$pid" || rc=$?
end=$(date -u +%Y-%m-%dT%H:%M:%S.%6NZ)
complete=''
if [[ "$rc" == 0 && -f ../wft_tables_cl1308_control_a01/complete.json ]]; then
    complete=$(sha256sum ../wft_tables_cl1308_control_a01/complete.json | cut -d' ' -f1)
fi
printf '{"run":"WF-TABLE-CL1308-a01","manifest":"%s","pc_claim":"%s","pid":%s,"started":"%s","finished":"%s","rc":%s,"complete_sha256":"%s"}\n' "$1" "$2" "$pid" "$start" "$end" "$rc" "$complete"
exit "$rc"
