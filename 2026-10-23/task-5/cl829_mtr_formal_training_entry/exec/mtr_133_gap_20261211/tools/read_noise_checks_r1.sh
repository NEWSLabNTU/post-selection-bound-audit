# Read-only: the install-time check records of the seed-06/08 noise package on this host, and the armed queue's state.
for R in /mnt/wd/thsxw/thsxw_mtr_womd0608_noise_pkg_20261212 /var/tmp/thsxw_mtr_womd0608_noise_pkg_20261212; do [ -d "$R" ] && break; done
echo "NOW $(date -Iseconds) $(hostname) $R"; cd "$R"; ls -l --time-style=+%H:%M | cut -c1-120
grep -rhE 'REHEARSAL_ALL_PASS|PREFLIGHT[A-Z_]* ?PASS|_PASS|refused' --include='*.log' --include='*.txt' . 2>/dev/null | sort | uniq -c | cut -c1-200 | head -n 30
tmux list-windows -a -F '#{session_name}:#{window_name}' 2>/dev/null
for q in "$R"/queue*.log "$R"/*/queue*.log; do [ -f "$q" ] && { echo "## $q"; tail -n 4 "$q" | cut -c1-200; }; done
echo READ_NOISE_CHECKS_END
