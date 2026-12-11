# CL992-S3 phase B: PC-side poller of a detached 142 job (owner 2026-12-07 18:46: the PC only polls receipts).
# Every INTERVAL seconds (the first after FIRST seconds) it sends the read-only job_status_142.sh through ssh142.py,
# appends one summary line per poll to OUT, and ends when the job's block shows exit.json, or after MAX polls.
# usage: bash poll_job_142.sh JOB_NAME OUT FIRST INTERVAL MAX      (run from T5)
JOB=$1; OUT=$2; FIRST=$3; INTERVAL=$4; MAX=$5
T5=D:/Codex/2026-10-23/task-5
ST=cl992_wayformer_womd_training_package/s3_exec/phase_b/scripts/job_status_142.sh
LOGD=cl471_wayformer_training/remote/ssh142_log
SSHA=$(sha256sum "$T5/$ST" | cut -c1-64)
cd "$T5" || exit 2
for i in $(seq 1 "$MAX"); do
  if [ "$i" = 1 ]; then sleep "$FIRST"; else sleep "$INTERVAL"; fi
  python -I -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script "$ST" --timeout 300 > /dev/null 2>&1
  N=$(grep "\"request_sha256\": \"$SSHA\"" $LOGD/index.jsonl | tail -n 1 | grep -o '"n": [0-9]*' | cut -d' ' -f2)
  S=$LOGD/${N}_10.2.15.142/stdout.txt
  B=$(grep -A3 "^== JOB $JOB\$" "$S")
  echo "$(date '+%F %T %z') poll=$i n=$N exit=[$(echo "$B" | grep '^exit.json' | cut -c10-)] last=[$(grep -A20 "^== JOB $JOB\$" "$S" | grep -E '^20[0-9]{2}-' | tail -n 1 | cut -c1-160)]" >> "$OUT"
  echo "$B" | grep -q '^exit.json' && { echo "JOB_EXIT poll=$i n=$N"; exit 0; }
done
echo "MAX_POLLS"
