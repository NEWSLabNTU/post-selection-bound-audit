# On the PC (science coordinator 12-13 18:26). Reads the two queues with read_short_r1.sh (read-only): 133 every STEP s, 139 every second time. Ends, so that the
# session reports, as soon as: a line to report at once appears that is not in SEEN; the first curve segment is computed on 133 (MODE curve); all
# rows are given out or the queue is done; or at UNTIL. A host that does not answer is tried again at the next turn only; 3 misses in a row end it.
# usage: watch_share_r3.sh MODE(curve|own139|end) STEP UNTIL("YYYY-MM-DD HH:MM") TAG
cd "D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211"; nap() { read -t "$1" < <(sleep "$1") || true; }
MODE=$1; STEP=$2; until=$(date -d "$3" +%s); TAG=$4; SEEN=records/share_flags_seen.txt; touch $SEEN; k=0; miss=0
get() { f=records/ssh$1_${TAG}_$(printf %03d $k).txt; timeout 90 ssh -o BatchMode=yes -o ConnectTimeout=20 thsxw@10.4.42.$1 'bash -s' < share_s34/read_short_r1.sh > $f 2>&1; echo "SSH_RC $?" >> $f; grep -q '^READ_END' $f; }
news() { grep -E '^FLAG |^Q .* SQ_WAIT card' $f | sed "s/^/$1 /" | tr -d '\r' | grep -vxFf $SEEN; }
while :; do k=$((k+1)); hosts=133; [ $((k % 2)) = 1 ] && hosts="133 139"; for h in $hosts; do
    if get $h; then [ $h = 133 ] && miss=0; n=$(news $h); [ -n "$n" ] && { echo "REPORT_NOW $(date -Iseconds) $f"; echo "$n"; echo "$n" >> $SEEN; echo "WATCH_END flag"; exit; }
      grep -E ' SQ_(NONE_LEFT|DONE)' $f > /dev/null && [ $h = 133 ] && { echo "WATCH_END rows given out $f"; grep '^Q ' $f | tail -n 3; exit; }
      [ "$MODE" = curve ] && [ $h = 133 ] && grep -qE ' SQ_COMPUTED shared 0[678] amp' $f && { echo "WATCH_END first curve $f"; grep -E ' SQ_(COMPUTED|CLAIMED) ' $f | tail -n 4; exit; }
      [ "$MODE" = own139 ] && [ $h = 139 ] && grep -qE ' SQ_COMPUTED own ' $f && { echo "WATCH_END first own segment of 139 $f"; grep -E ' SQ_(COMPUTED|ZERO|TURN)' $f | tail -n 5; exit; }
      echo "ok $h $k $(date +%H:%M) $(grep '^Q ' $f | tail -n 1 | cut -c1-170)"
    else echo "MISS $h $k $(date +%H:%M) $(tail -n 2 $f | tr '\n' ' ' | cut -c1-160)"; [ $h = 133 ] && miss=$((miss+1)); [ $miss -ge 3 ] && { echo "WATCH_END 133 did not answer 3 times"; exit; }; fi; nap 7; done
  [ "$(date +%s)" -ge "$until" ] && { echo "WATCH_END time $f"; exit; }; nap "$STEP"; done
