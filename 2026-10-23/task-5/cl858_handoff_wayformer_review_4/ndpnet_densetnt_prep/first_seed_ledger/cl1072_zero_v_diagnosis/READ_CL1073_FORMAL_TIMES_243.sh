set -eu
echo SERVER_TIME "$(date -Is)"
S07=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210/runtime_s07_formal_20261210
S08=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
for s in 07 08; do
 if test "$s" = 07; then d="$S07"; f="$d/run.log"; else d="$S08"; f="$d/production.log"; fi
 printf "FORMAL_SEED_%s\n" "$s"
 stat -c 'LOG_BTIME %w LOG_MTIME %y' "$f"
 head -30 "$f" | grep -E '(^NDP_LEDGER_PROGRESS |START|^[0-9]{4}-[0-9]{2}-[0-9]{2})' | head -4 || :
 tail -50 "$f" | grep -E '^NDP_LEDGER_PROGRESS |NDP0[78]_FORMAL_READBACK_COMPLETE' | tail -2 || :
 if test -f "$d/exit.txt"; then cat "$d/exit.txt"; stat -c 'EXIT_MTIME %y' "$d/exit.txt"; else echo EXIT_ABSENT; fi
done

