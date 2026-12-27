nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# Read-only: did the finished DenseTNT 08 ledger and its helper sessions on 133 stay as they were. No database is opened.
N=/var/tmp/thsxw_dense08_root_20261211; R=$N/runtime/full_densetnt_20261008; W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
echo "NOW $(date -Is)"
echo "--- sessions of this line"; tmux ls 2>/dev/null | grep -i dense || echo "none"
echo "--- exit codes"; for f in "$R"/exit_code.txt "$W"/runtime/full_densetnt_2026100[67]/exit_code.txt; do test -f "$f" && echo "$f $(cat "$f") $(stat -c %y "$f")" || echo "not there: $f"; done
echo "--- ledger files"; stat -c '%s %y %n' "$N"/ledger_densetnt_20261008/* "$W"/ledger_densetnt_2026100[67]/*
echo "--- python processes that name this line"; pgrep -af 'densetnt|ndpnet|dense08|n0_' | grep -v pgrep | cut -c1-220 || true
echo "END"
