# CL715 s28 (read-only, launches nothing): dry run of s26's parsing lines (live-process check, built and recent actions, limit),
# so that the relaunch's arithmetic is checked on the server before the one launch. Copied from s26 (21ffed60) lines unchanged.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
S=$D/b/s20261008
LIVE=$(ps -u thsxw -o pid=,args= | awk '$2 ~ /python$/ && / -m cl131[.]ledger / && /s20261008[/]ledger/ {print $1}')
ALL=$(grep -o '"all_actions":[0-9]*' $D/out/counts.json | cut -d: -f2)
DONEA=$(grep -o '"n_actions":[0-9]*' $S/ledger/LEDGER.jsonl | cut -d: -f2 | awk '{s+=$1} END{print s+0}')
NOW=$(date +%s)
RECENT=$(grep -o '"file":"[^"]*","n_actions":[0-9]*' $S/ledger/LEDGER.jsonl | sed 's/"file":"\([^"]*\)","n_actions":\([0-9]*\)/\1 \2/' | \
  while read f n; do m=$(stat -c %Y $S/ledger/$f 2>/dev/null || echo 0); [ $m -ge $((NOW-3600)) ] && echo $n; done | awk '{s+=$1} END{print s+0}')
REM=$((ALL-DONEA))
echo "all_actions=$ALL built_actions=$DONEA remaining=$REM actions_in_last_3600s=$RECENT rows=$(wc -l < $S/ledger/LEDGER.jsonl)"
LIM=$(awk -v r=$REM -v a=$RECENT 'BEGIN{x=r/(a/3600.0); l=int(1.5*x); if (l<3600) l=3600; printf "%d", l}')
EX=$(awk -v r=$REM -v a=$RECENT 'BEGIN{printf "%d", r/(a/3600.0)}')
echo "extrapolated_remaining_s=$EX limit_s=$LIM"
echo "live ledger pids now (expected: the chain process): $LIVE"
echo "=== end"
