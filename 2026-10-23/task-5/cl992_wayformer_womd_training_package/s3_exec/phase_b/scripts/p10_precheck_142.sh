set -u
# CL992-S3 phase B, P10 precheck on 142 (read-only; writes nothing).  Before the P10 job: digests of the deployed P10
# code and of what it imports, the bound config digest, that logs/p10 and logs/p10_child are absent, the lzf roots'
# DONE_LZF count and 0.h5 bytes, disk, memory, load and CPU count, the step 6-8 job's exit record, and own processes.
# Nothing goes to the null device: absent files are guarded instead.  No here-documents.
export LC_ALL=C
W=/tmp3/thsxw_wf/womd_v1
C=$W/code
CFG=/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
DEP=/home/thsxw/wf_train/entry
cnt() { local n=0 f; for f in "$@"; do [ -e "$f" ] && n=$((n + 1)); done; echo $n; }
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "== deployed code"
for f in s3_read_all_r2.sh s3_read_all_wf_r2.py s3checks_r3.py s3_config_wf.py s3_paths_wf.py s3_guard.py s3_run_child.py TRAIN_SHARDS_v1.txt controller_142.json s3_controller_wf_r4a.py; do
  [ -f "$C/$f" ] && sha256sum "$C/$f" || echo "ABSENT $C/$f"
done
echo "== config"; [ -f "$CFG" ] && sha256sum "$CFG" || echo "ABSENT $CFG"
echo "== entry dir $DEP (names, sizes)"; [ -d "$DEP" ] && ls -la "$DEP" || echo "ABSENT $DEP"
echo "== p10 outputs"; for d in "$W/logs/p10" "$W/logs/p10_child"; do [ -e "$d" ] && echo "PRESENT $d" || echo "ABSENT $d"; done
echo "== jobs dir"; ls -la "$W/logs/jobs"
for J in "$W"/logs/jobs/*/; do [ -e "$J/exit.json" ] && echo "$(basename "$J") exit $(cat "$J/exit.json")"; done
echo "== lzf roots DONE_LZF=$(cnt $W/cache_lzf/*/DONE_LZF.json) roots=$(cnt $W/cache_lzf/training-*)"
tot=0; for f in $W/cache_lzf/training-*/0.h5; do tot=$((tot + $(stat -c %s "$f"))); done; echo "lzf 0.h5 total bytes $tot"
tot=0; for f in $W/cache_lzf/training-*/file_list.pkl; do tot=$((tot + $(stat -c %s "$f"))); done; echo "lzf file_list.pkl total bytes $tot"
echo "== df/mem/load/cpu"; df -B1 /tmp3 | tail -n 1; grep -E 'MemTotal|MemAvailable|SwapFree' /proc/meminfo; cat /proc/loadavg; nproc
echo "== own processes"
ps -u "$(id -u)" -o pid=,etimes=,rss=,stat=,args= | grep -E 'python|bash .*job' | grep -v grep | cut -c1-200 || echo "NONE"
echo "CLOCK_END $(date '+%F %T %z')"
