#!/usr/bin/env bash
# CL807 seed 08, step B local checks: bash -n on every derived seed-08 shell script (the 142 heredoc Python is not
# compiled by bash -n), then the local dry run of install_s08_roots_142.sh's Python part on the built archives.
# Writes only a temporary stand-in folder under WORK_PARENT, removed by the dry run itself.
# usage: bash check_s08_launchers_local.sh WORK_PARENT
set -u
cd "$(dirname "$0")"
bad=0
for f in prepare_s08_roots_142.sh install_s08_roots_142.sh start_s08_s4_142.sh read_s08_s4_status_142.sh \
         read_s08_s4_status_wait_142.sh start_s08_shard0_142.sh read_s08_first_window_wait_142.sh \
         start_s08_shards_rest_142.sh read_s08_shards_status_142.sh read_s08_shards_status_wait_142.sh \
         wait_s08_shards_local.sh; do
    if bash -n "$f" 2>&1; then
        echo "SYNTAX OK $f $(sha256sum "$f" | cut -d' ' -f1)"
    else
        echo "SYNTAX FAIL $f"
        bad=$((bad + 1))
    fi
done
echo "=== dry run install"
python -I -B dryrun_install_s08_local.py "$1" 2>&1
rc=$?
echo "dryrun rc=$rc"
[ "$rc" -eq 0 ] || bad=$((bad + 1))
echo "CHECK_S08_LAUNCHERS failures=$bad"
[ "$bad" -eq 0 ] && echo "RESULT PASS" || echo "RESULT FAIL"
