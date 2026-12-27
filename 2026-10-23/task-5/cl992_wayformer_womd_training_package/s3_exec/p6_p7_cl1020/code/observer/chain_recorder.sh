#!/bin/bash
# Read-only recorder of one seed's later chain, in tmux.  usage: chain_recorder.sh WAITER_DIR SETS_PREFIX LOG SECONDS
# Every 30 min, and within a minute of a new event: time, card, our processes, sealed count, last event, console tail, free disk.
# It starts nothing on the card, sends no signal, and writes only LOG.  It ends when the chain has ended, after SECONDS, or when LOG.end exists.
W=$1; S=$2; L=$3; T0=$(date +%s); beat=0; lines=-1
pid=$(sed -n 's/.*"kind": "armed", "pid": \([0-9]*\).*/\1/p' $W/events.jsonl | tail -n 1)
echo "# start $(date '+%F %T %z') pid $$ waiter $pid" >> "$L"
while [ $(( $(date +%s) - T0 )) -lt "$4" ] && [ ! -e "$L.end" ]; do
  n=$(date +%s); k=$(wc -l < $W/events.jsonl); gone=0; [ -d /proc/$pid ] || gone=1
  failed=$(ls -d $S*/FAILED.json 2>/dev/null | tr '\n' ' ')
  if [ "$k" != "$lines" ] || [ $(( n - beat )) -ge 1800 ] || [ $gone = 1 ]; then
    { echo "READING $(date '+%F %T %z')"
      timeout 60 nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
      echo "SEALED_COUNT $(grep -c '"kind": "segment_end".*"sealed": true' $W/events.jsonl)"
      tail -n 2 $W/events.jsonl | cut -c1-700
      f=$(ls -t $W/console_* | head -n 1); echo "$(basename $f) $(tail -n 1 $f | cut -c1-400)"
      echo "DISK_FREE $(df -B1 --output=avail $W | tail -n 1)"
      [ -n "$failed" ] && echo "FAILED_FILE $failed"
      [ -e $W/EXIT.json ] && echo "CHAIN_EXIT $(cat $W/EXIT.json)"
      [ $gone = 1 ] && echo "WAITER_GONE $pid"
    } >> "$L"
    lines=$k; beat=$n
  fi
  [ $gone = 1 ] && break
  sleep 60
done
echo "# end $(date '+%F %T %z')" >> "$L"
