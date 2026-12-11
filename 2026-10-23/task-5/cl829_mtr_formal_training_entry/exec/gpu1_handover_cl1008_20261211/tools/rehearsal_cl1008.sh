#!/bin/bash
# CL1008 party A stand-in rehearsal on 142.  CPU only; touches only $W/rehearsal_01 (stand-in roots).
# Shortened deadlines and poll intervals are passed as parameters and logged by the waiter (START record).
set -u
W=/tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008
PY="/usr/bin/python3 -I -S -B"
WT=$W/waiter_tp_cl1008.py
RH=$W/rehearsal_01
test ! -e "$RH" || { echo "REHEARSAL_ROOT_EXISTS $RH"; exit 5; }
mkdir -p "$RH"

mkcase() {  # $1 case  $2 end(0/1)  $3 gpu(empty/busy/absent)  $4 readcheck(0/1)  $5 standin exit code
  C=$RH/$1
  mkdir -p "$C/wf06/runs/standinrun" "$C/configs"
  if [ "$2" = 1 ]; then echo '{}' > "$C/wf06/runs/standinrun/run_end_record.json"; fi
  case "$3" in
    empty) : > "$C/gpu_apps.txt" ;;
    busy) echo "1359" > "$C/gpu_apps.txt" ;;
    absent) : ;;
  esac
  if [ "$4" = 1 ]; then echo '{}' > "$C/configs/readcheck.json"; fi
  printf '#!/bin/bash\ndate -u +%%s.%%N >> "$(dirname "$0")/calls.txt"\necho "STANDIN_LAUNCH args=[$*] exit=%s"\nexit %s\n' "$5" "$5" > "$C/launch_standin.sh"
  SHA=$(sha256sum "$C/launch_standin.sh" | cut -d' ' -f1)
}
dl() { date -d "$1" +%Y-%m-%dT%H:%M:%S%:z; }
runw() {  # $1 case, rest extra args
  local c=$1; shift
  C=$RH/$c
  $PY "$WT" --mode rehearsal --wf06-end-glob "$C/wf06/runs/*/run_end_record.json" \
    --readcheck-config "$C/configs/readcheck.json" --launch "$C/launch_standin.sh" --launch-sha256 "$SHA" \
    --gpu-query "file:$C/gpu_apps.txt" --state-dir "$C/state" "$@" > "$C/waiter.stdout" 2> "$C/waiter.stderr"
  echo $? > "$C/waiter.rc"
}
summ() {  # $1 case
  $PY - "$RH/$1" <<'PY'
import json, os, sys
c = sys.argv[1]
rd = lambda n: open(os.path.join(c, n)).read() if os.path.exists(os.path.join(c, n)) else None
rows = [json.loads(l) for l in (rd('state/waiter.log') or '').splitlines() if l.strip()]
calls = [float(x) for x in (rd('calls.txt') or '').split()]
fin = [r for r in rows if r['event'] == 'FINAL']
start = [r for r in rows if r['event'] == 'START']
callrow = [r for r in rows if r['event'] == 'CALL']
res = {'case': os.path.basename(c), 'waiter_rc': int(rd('waiter.rc')) if rd('waiter.rc') else None,
       'b_rc': int(rd('b.rc')) if rd('b.rc') else None, 'calls': len(calls), 'call_unix': calls,
       'created_unix': float(rd('created_unix')) if rd('created_unix') else None,
       'events': [r['event'] for r in rows], 'outcomes': [r.get('outcome') for r in fin],
       'launch_rc': [r.get('launch_rc') for r in fin if 'launch_rc' in r],
       'stdout_tail': [r.get('stdout_tail', '')[-200:] for r in fin if 'stdout_tail' in r],
       'start_params': [{'poll_s': r['params']['poll_s'], 'deadline': r['params']['deadline'],
                         'overrides': sorted(r['overrides'])} for r in start],
       'call_logged_unix': [r['unix'] for r in callrow],
       'log_bytes': os.path.getsize(os.path.join(c, 'state/waiter.log')) if os.path.exists(os.path.join(c, 'state/waiter.log')) else 0,
       'stdout_first': (rd('waiter.stdout') or '')[:200]}
print('CASE_RESULT ' + json.dumps(res, sort_keys=True))
PY
}

echo "REHEARSAL_START $(date +%Y-%m-%dT%H:%M:%S%:z)"
sha256sum "$WT" "$W/launch_tp_a1.sh"

mkcase R1_pass 1 empty 0 0;            runw R1_pass --poll-s 2 --deadline "$(dl '+60 seconds')"; summ R1_pass
mkcase R2_no_end 0 empty 0 0;          runw R2_no_end --poll-s 2 --deadline "$(dl '+12 seconds')"; summ R2_no_end
mkcase R3_gpu_busy 1 busy 0 0;         runw R3_gpu_busy --poll-s 2 --deadline "$(dl '+12 seconds')"; summ R3_gpu_busy
mkcase R4_readcheck 1 empty 1 0;       runw R4_readcheck --poll-s 2 --deadline "$(dl '+12 seconds')"; summ R4_readcheck
mkcase R5_latency 0 empty 0 0
( sleep 25; mkdir -p "$RH/R5_latency/wf06/runs/standinrun"; date -u +%s.%N > "$RH/R5_latency/created_unix"; echo '{}' > "$RH/R5_latency/wf06/runs/standinrun/run_end_record.json" ) &
TOG=$!
runw R5_latency --deadline "$(dl '+120 seconds')"; wait $TOG; summ R5_latency
mkcase R6_sha_mismatch 1 empty 0 0;    SHA=0000000000000000000000000000000000000000000000000000000000000000
                                       runw R6_sha_mismatch --poll-s 2 --deadline "$(dl '+30 seconds')"; summ R6_sha_mismatch
mkcase R7_deadline_past 1 empty 0 0;   runw R7_deadline_past --poll-s 2 --deadline "$(dl '-60 seconds')"; summ R7_deadline_past
mkcase R8_second 0 empty 0 0
C8=$RH/R8_second
$PY "$WT" --mode rehearsal --wf06-end-glob "$C8/wf06/runs/*/run_end_record.json" --readcheck-config "$C8/configs/readcheck.json" \
  --launch "$C8/launch_standin.sh" --launch-sha256 "$SHA" --gpu-query "file:$C8/gpu_apps.txt" --state-dir "$C8/state" \
  --poll-s 2 --deadline "$(dl '+15 seconds')" > "$C8/waiter.stdout" 2> "$C8/waiter.stderr" &
APID=$!
sleep 3
$PY "$WT" --mode rehearsal --wf06-end-glob "$C8/wf06/runs/*/run_end_record.json" --readcheck-config "$C8/configs/readcheck.json" \
  --launch "$C8/launch_standin.sh" --launch-sha256 "$SHA" --gpu-query "file:$C8/gpu_apps.txt" --state-dir "$C8/state" \
  --poll-s 2 --deadline "$(dl '+15 seconds')" > "$C8/b.stdout" 2> "$C8/b.stderr"
echo $? > "$C8/b.rc"
wait $APID; echo $? > "$C8/waiter.rc"; summ R8_second
mkcase R9_nonzero_rearm 1 empty 0 3;   runw R9_nonzero_rearm --poll-s 2 --deadline "$(dl '+60 seconds')"
C9=$RH/R9_nonzero_rearm
$PY "$WT" --mode rehearsal --wf06-end-glob "$C9/wf06/runs/*/run_end_record.json" --readcheck-config "$C9/configs/readcheck.json" \
  --launch "$C9/launch_standin.sh" --launch-sha256 "$SHA" --gpu-query "file:$C9/gpu_apps.txt" --state-dir "$C9/state" \
  --poll-s 2 --deadline "$(dl '+60 seconds')" > "$C9/b.stdout" 2> "$C9/b.stderr"
echo $? > "$C9/b.rc"; summ R9_nonzero_rearm
mkcase R10_gpu_query_fail 1 absent 0 0; runw R10_gpu_query_fail --poll-s 2 --deadline "$(dl '+12 seconds')"; summ R10_gpu_query_fail
mkcase R11_poll_too_long 1 empty 0 0;  runw R11_poll_too_long --poll-s 25 --deadline "$(dl '+60 seconds')"; summ R11_poll_too_long
mkcase R12_real_override 1 empty 0 0
C12=$RH/R12_real_override
$PY "$WT" --mode real --state-dir "$C12/state" > "$C12/waiter.stdout" 2> "$C12/waiter.stderr"; echo $? > "$C12/waiter.rc"; summ R12_real_override

echo "== R13 detached: started like the arm command (setsid nohup, stdin /dev/null); the end record appears 90 s later"
mkcase R13_detached 0 empty 0 0
C13=$RH/R13_detached
mkdir -p "$C13/state"
setsid nohup bash -c "sleep 90; date -u +%s.%N > '$C13/created_unix'; echo '{}' > '$C13/wf06/runs/standinrun/run_end_record.json'" > /dev/null 2>&1 < /dev/null &
cd /home/thsxw
setsid nohup $PY "$WT" --mode rehearsal --wf06-end-glob "$C13/wf06/runs/*/run_end_record.json" --readcheck-config "$C13/configs/readcheck.json" \
  --launch "$C13/launch_standin.sh" --launch-sha256 "$SHA" --gpu-query "file:$C13/gpu_apps.txt" --state-dir "$C13/state" \
  --deadline "$(dl '+600 seconds')" > "$C13/state/stdout.txt" 2>&1 < /dev/null &
echo "R13_WAITER_PID $! started $(date +%Y-%m-%dT%H:%M:%S%:z); read back in a later call"

echo "== read-only probes on the real paths (no call, no lock)"
$PY "$WT" --mode real --dry-eval
echo "== launch script CARD query exactly as line 20, stdout and stderr apart"
nvidia-smi -i 1 --query-gpu=uuid,pci.bus_id,name,mig.mode.current --format=csv,noheader > "$RH/card.out" 2> "$RH/card.err"; echo "CARD_RC $?"
echo "CARD_STDOUT [$(cat "$RH/card.out")]"; echo "CARD_STDERR [$(cat "$RH/card.err")]"
test "$(cat "$RH/card.out")" = "GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, 00000001:01:00.0, NVIDIA A100-PCIE-40GB, Disabled" && echo CARD_MATCH || echo CARD_MISMATCH
nvidia-smi -i 1 --query-gpu=memory.used --format=csv,noheader,nounits > "$RH/used.out" 2> "$RH/used.err"; echo "USED_RC $? [$(cat "$RH/used.out")] ERR[$(cat "$RH/used.err")]"
nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader > "$RH/apps.out" 2> "$RH/apps.err"; echo "APPS_RC $? [$(cat "$RH/apps.out")] ERR[$(cat "$RH/apps.err")]"
echo "REHEARSAL_DONE $(date +%Y-%m-%dT%H:%M:%S%:z)"
