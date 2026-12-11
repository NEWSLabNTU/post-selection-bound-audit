set -u
# CL992-S3 phase B, P10 on 142 as one detached job (owner 2026-12-08: P10 under the r2 reader, then s3checks_r3.py p10;
# write only this task's womd_v1 directory; delete nothing; status by /proc).  Order (plan r4 section 3 "Gate scan log",
# supplement A section 5 item 3): the hand gate scan before P10 with s3_controller_wf_r4a.py controller_142.json
# --gate-shards-once (into the shared gate_scans.jsonl; waits 600 s while a CL807 cpu-shard runs) -> the P10 driver
# s3_read_all_r3.sh (this job's input; r2 with the one missing space before the --config path repaired): the reader
# s3_read_all_wf_r2.py under s3_run_child.py, then s3checks_r3.py p10 with the bound config and its digest.
# Resume: a P10_check.txt ending in "RESULT P10 PASS" is kept (exit 0); logs/p10 present without a check receipt is a
# stop (exit 6: the reader refuses an existing receipt folder and nothing is deleted).
# Exit codes (exit.json): 0 P10 PASS; 6 logs/p10 exists without a check result; 7 the driver ended without
# "RESULT P10 PASS" (reader or check failed; the driver's rc and the receipts' last lines are in stdout.txt); 10 gate error.
# No here-documents.  CPU only (CUDA_VISIBLE_DEVICES='' in the driver).  A resource line every 300 s while the job runs.
# usage (by the launch script): setsid nohup bash p10_job_142.sh JOB_DIR > JOB_DIR/stdout.txt 2>&1 &
export LC_ALL=C
J=${1:?job dir}
W=/tmp3/thsxw_wf/womd_v1
PY=/home/thsxw/cl464/venv310/bin/python
C=$W/code
P=$W/logs/p10
PC=$W/logs/p10_child
log() { echo "$(date '+%F %T %z') $*"; }
finish() {
  printf '{"exit_code":%s,"stage":"%s","ended_at":"%s"}\n' "$1" "$2" "$(date -Iseconds)" > "$J/exit.json"
  log "EXIT $1 $2"; exit "$1"
}
lastline() { [ -e "$1" ] && grep -v '^[[:space:]]*$' "$1" | tail -n 1; return 0; }
sampler() {
  while [ -d "/proc/$1" ]; do
    echo "$(date -Iseconds) df_tmp3_avail=$(df -B1 --output=avail /tmp3 | tail -n 1 | tr -d ' ') memavail_kb=$(awk '/MemAvailable/{print $2}' /proc/meminfo) load=$(cut -d' ' -f1-3 /proc/loadavg) reader_rss=[$(for p in $(pgrep -f 's3_read_all_wf_r2.py|s3checks_r3.py p10'); do [ -e /proc/$p/status ] && echo "$p $(grep VmRSS /proc/$p/status | tr -s ' \t' ' ')"; done | tr '\n' ';')] p10_files=$(ls $P 2>&1 | wc -l)"
    sleep 300
  done >> "$J/resource_log.txt"
}
log "START job $J pid=$$"
printf '{"pid":%s,"started_at":"%s"}\n' "$$" "$(date -Iseconds)" > "$J/start.json"
sampler $$ &
( cd $C && sha256sum s3_read_all_r2.sh s3_read_all_wf_r2.py s3checks_r3.py s3_config_wf.py s3_paths_wf.py s3_guard.py s3_run_child.py TRAIN_SHARDS_v1.txt controller_142.json s3_controller_wf_r4a.py; sha256sum "$J/s3_read_all_r3.sh" /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json /home/thsxw/wf_train/entry/*.py ) > "$J/code_sha256.txt" 2>&1
log "code digests: $(wc -l < "$J/code_sha256.txt") lines -> $J/code_sha256.txt"
last=$(lastline "$PC/P10_check.txt")
[ "$last" = "RESULT P10 PASS" ] && { log "P10 kept: $PC/P10_check.txt [$last]"; finish 0 kept; }
[ -e "$P" ] && { log "STOP $P exists, check result [$last]"; finish 6 p10-exists; }
while :; do
  ( cd $C && $PY -B s3_controller_wf_r4a.py controller_142.json --gate-shards-once ) >> "$J/gate_log.txt" 2>&1; G=$?
  case $G in
    0) log "GATE clear before P10"; break ;;
    8) log "GATE_HOLD before P10 (CL807 cpu-shard running); waiting 600 s"; sleep 600 ;;
    *) log "GATE_ERROR before P10 rc=$G"; finish 10 gate-error ;;
  esac
done
log "P10 driver start"
bash "$J/s3_read_all_r3.sh" >> "$J/driver.out" 2>&1; rc=$?
log "P10 driver rc=$rc driver_last=[$(lastline "$J/driver.out" | cut -c1-300)]"
log "child_reader=[$(tr -d '\n ' < "$PC/child_reader.json" 2>&1 | cut -c1-400)]"
log "reader_stop=[$(lastline "$P/p10_reader_stop.txt" | cut -c1-300)]"
last=$(lastline "$PC/P10_check.txt")
log "P10 check last=[$last]"
[ "$last" = "RESULT P10 PASS" ] && finish 0 done || finish 7 p10-not-pass
