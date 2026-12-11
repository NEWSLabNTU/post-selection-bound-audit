# r3 of poll_job_142_r2.sh (which stays as delivered; status script job_status_142_r4.sh for the P10 job). r2 header: PC-side poller of a detached 142 job.  Changes: the wrapper's whole
# output of every poll is appended to FULL (owner 2026-12-07 22:47: poll output is kept, never sent to /dev/null), the
# status script is job_status_142_r3.sh (liveness by /proc), and the poll number is read from the wrapper's own
# "[ssh_log] #N" line in that output.
# Every INTERVAL seconds (the first after FIRST seconds) it sends the read-only status script through ssh142.py, appends
# the output to FULL and one summary line to OUT, and ends when the job's block shows exit.json, or after MAX polls.
# usage: bash poll_job_142_r2.sh JOB_NAME OUT FULL FIRST INTERVAL MAX      (run from T5)
JOB=$1; OUT=$2; FULL=$3; FIRST=$4; INTERVAL=$5; MAX=$6
T5=D:/Codex/2026-10-23/task-5
ST=cl992_wayformer_womd_training_package/s3_exec/phase_b/scripts/job_status_142_r4.sh
cd "$T5" || exit 2
for i in $(seq 1 "$MAX"); do
  if [ "$i" = 1 ]; then sleep "$FIRST"; else sleep "$INTERVAL"; fi
  TMPO="$FULL.poll$i"
  python -I -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script "$ST" --timeout 300 > "$TMPO" 2>&1
  RC=$?
  { echo "######## poll $i rc=$RC $(date '+%F %T %z')"; cat "$TMPO"; } >> "$FULL"
  N=$(grep -oE '^\[ssh_log\] #[0-9]+' "$TMPO" | tail -n 1 | tr -dc '0-9')
  B=$(grep -A3 "^== JOB $JOB\$" "$TMPO")
  echo "$(date '+%F %T %z') poll=$i rc=$RC n=$N exit=[$(echo "$B" | grep '^exit.json' | cut -c10-)] run=[$(echo "$B" | grep -E '^(RUNNING|NO_EXIT)' | cut -c1-80)] counts=[$(grep '^== counts' "$TMPO" | cut -c11-)] last=[$(grep -A20 "^== JOB $JOB\$" "$TMPO" | grep -E '^20[0-9]{2}-' | tail -n 1 | cut -c1-160)]" >> "$OUT"
  echo "$B" | grep -q '^exit.json' && { echo "JOB_EXIT poll=$i n=$N"; exit 0; }
  echo "$B" | grep -q '^NO_EXIT' && { echo "JOB_GONE_WITHOUT_EXIT poll=$i n=$N"; exit 3; }
done
echo "MAX_POLLS"
