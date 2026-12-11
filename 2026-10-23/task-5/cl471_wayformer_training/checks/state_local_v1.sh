#!/usr/bin/env bash
# CL471 read-only local state (resume check, 2026-11-22).
cd "$(dirname "$0")/.."
date -Iseconds
echo "=== script SHAs"; sha256sum remote/pipeline_local.sh remote/watch_launch.sh remote/xfer_batch.sh remote/s_receipts.sh remote/formal_daemon.py remote/make_config.py PROGRESS_CL471.md REPORT_CL471_DDP_TEST.md
echo "=== SHAs recorded in PROGRESS"; grep -n -o '`remote\[a-z_]*\.sh` v[0-9]（`[0-9a-f]*' PROGRESS_CL471.md
echo "=== pipeline"; tail -n 8 raw/pipeline_local.log; echo "done=$(wc -l < raw/pipeline_done.txt)"
echo "=== vpn log"; cat raw/vpn_reconnect.log
echo "=== watcher"; tail -n 3 raw/watch_launch.log
echo "=== probes"
for h in 10.4.42.241 10.2.15.142; do timeout 4 bash -c "</dev/tcp/$h/22" 2>/dev/null && echo "$h:22 open" || echo "$h:22 unreachable"; done
