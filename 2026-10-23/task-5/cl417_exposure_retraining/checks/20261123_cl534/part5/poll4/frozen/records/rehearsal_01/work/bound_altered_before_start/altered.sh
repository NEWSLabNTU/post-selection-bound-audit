# CL417 poll4 (CL534 part 5 B): the fields of poll2_probe.sh, plus those of watcher v4, its start check and M_Y.  Read-only: creates, changes and signals nothing.
# The start check's code paths are used by shell builtins only, so no external command carries one on its argv (the watcher's smoke stop matches on argv).
# A saved hold is printed before any look at processes.  Otherwise: the count, then the watcher's liveness, then its records, so a process that ends in
# between is never shown alive with a count of 0, and what is read of a process that is gone is its last word.  All of this comes before M_X's find and df.
# Inherited exception to "named PIDs only", for the reviewer's ruling: the watchers count looks at every process of this account, as poll2_probe.sh does.
# Its pattern means the same as poll2's and does not match itself, so it cannot make the installer's own look find "a watcher".
# A start check whose job is gone: "no" only where a saved clean stop or the job's record shows that its child has ended; otherwise "unreadable".
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
export LC_ALL=C
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
Y=$H/my_r2
W=$H/ctl/watch4
echo "time=$(date -Iseconds)"
now=$(date +%s)

there() { [ -e "$1" ] || [ -L "$1" ]; }
open_dir() { [ -d "$1" ] && [ -r "$1" ] && [ -x "$1" ]; }
pid_in() {  # sets pid: absent, bad, or the number in the file
  local v
  pid=absent
  there "$1" || return 0
  pid=bad
  { [ -f "$1" ] && [ -r "$1" ]; } || return 0
  v=$(< "$1")
  if [[ $v =~ ^[1-9][0-9]{0,8}$ ]]; then pid=$v; fi
}
argv_has() {  # PID PATTERN: a process of this account with an argv element that matches as a whole
  local -a words=()
  local word
  case $1 in ''|*[!0-9]*) return 1;; esac
  [ -O "/proc/$1" ] || return 1
  mapfile -d '' -t words 2>/dev/null < "/proc/$1/cmdline" || return 1
  for word in "${words[@]}"; do
    if [[ $word == $2 ]]; then return 0; fi
  done
  return 1
}
older() {  # FILE SECONDS: older than that, or its time cannot be judged
  local t
  t=$(stat -c %Y "$1" 2>/dev/null)
  [[ $t =~ ^[0-9]+$ ]] || return 0
  (( now - t > $2 || t - now > 120 ))
}
records() {  # what the watcher saved: sets w_dir, phase, alert, w_err, why, smoke_tag, smoke_clean
  local f ln n found=0 saved= tag= clean= state_why= in_my=no
  local -a first=() st=()
  local stamp_re='^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}[+-][0-9]{4} (.*)$'
  local phase_re='^  "phase": "([a-z_]+)",?$'
  local why_re='^  "why": "(.*)",?$'
  local tag_re='^  "smoke_tag": "(b[23])",?$'
  local clean_re='^  "smoke_stopped_clean": (true|false),?$'
  phase=none
  alert=none
  w_err=none
  why=
  smoke_tag=
  smoke_clean=
  w_dir=absent
  if there "$W"; then
    w_dir=bad
    if open_dir "$W"; then w_dir=ok; fi
  elif ! open_dir "$H/ctl"; then
    w_dir=bad
  fi
  if [ "$w_dir" = bad ]; then
    phase=unreadable
    alert=unreadable
    w_err=unreadable
  fi
  if [ "$w_dir" = ok ]; then
    for f in "$W"/ALERT*; do
      there "$f" || continue
      alert=present
      if [ -z "$why" ] && [ -f "$f" ] && [ -r "$f" ]; then
        first=()
        mapfile -t -n 1 first 2>/dev/null < "$f"
        why=${first[0]}
        if [[ $why =~ $stamp_re ]]; then why=${BASH_REMATCH[1]}; fi
      fi
    done
    # state.json is json.dump(indent=1, sort_keys=True): the keys of "my" stand at exactly two spaces
    if there "$W/state.json"; then
      phase=unreadable
      if [ -f "$W/state.json" ] && [ -r "$W/state.json" ]; then
        mapfile -t st 2>/dev/null < "$W/state.json"
        n=${#st[@]}
        if [ "$n" -gt 1 ] && [ "${st[0]}" = '{' ] && [ "${st[n-1]}" = '}' ]; then
          for ln in "${st[@]}"; do
            case "$ln" in ' "my": {') in_my=yes; continue;; ' }'|' },') in_my=no; continue;; esac
            [ "$in_my" = yes ] || continue
            if [[ $ln =~ $phase_re ]]; then
              saved=${BASH_REMATCH[1]}
              found=$((found + 1))
            elif [[ $ln =~ $why_re ]]; then
              state_why=${BASH_REMATCH[1]}
            elif [[ $ln =~ $tag_re ]]; then
              tag=${BASH_REMATCH[1]}
            elif [[ $ln =~ $clean_re ]]; then
              clean=${BASH_REMATCH[1]}
            fi
          done
          if [ "$found" = 1 ]; then
            case "$saved" in waiting_mx_end|waiting_card|smoke|waiting_card_for_launch|launching|launched|held) phase=$saved;; esac
            smoke_tag=$tag
            smoke_clean=$clean
          fi
        fi
      fi
    fi
    if there "$W/watch.err"; then
      w_err=empty
      if [ -s "$W/watch.err" ] || [ ! -f "$W/watch.err" ]; then w_err=nonempty; fi
    fi
  fi
  if [ -z "$why" ]; then why=$state_why; fi
  why=${why//[![:print:]]/?}
  why=${why:0:200}
  if [ -z "$why" ]; then why=none; fi
}
is_held() { [ "$phase" = held ] || [ "$alert" = present ]; }
show() {
  printf 'hold_why=%s\n' "$why"
  echo "watch=$watch"
  echo "watch_phase=$phase"
  echo "watch_alert=$alert"
  echo "watch_err=$w_err"
}
ended_by_record() {  # FILE: a start-check job's end record that shows its child has ended or was never started (job_formal_local.py 904-970)
  local -a rec=()
  local line
  local state_re='"state": "([a-z_]+)"'
  { [ -f "$1" ] && [ -r "$1" ]; } || return 1
  mapfile -t -n 1 rec 2>/dev/null < "$1"
  line=${rec[0]}
  [[ $line == '{'*'}' ]] || return 1
  [[ $line =~ $state_re ]] || return 1
  # run_wait_limit_passed and stopped_step can leave the child running; stopped_card can name the run's own leftovers
  case ${BASH_REMATCH[1]} in
    never_started|stopped_precheck|stopped_local_budget|run_failed|stopped_oom|stopped_disturbed|completed_finished|completed_controlled_stopped) return 0;;
    stopped_card)
      if [[ $line == *'"started_runs": []'* ]]; then return 0; fi
      [[ $line != *'"own_process"'* ]];;
    *) return 1;;
  esac
}

# a hold that is already saved cannot be undone by anything read later, so it goes out first
records
early=no
if is_held; then
  early=yes
  watch=held
  show
fi
found=$(pgrep -u thsxw -f 'watch_24[1]')
case $? in
  0|1) set -- $found; watchers=$#;;
  *) watchers=unreadable;;
esac
echo "watchers=$watchers"
pid_in "$W/watch.pid"
w_pid=$pid
w_live=no
if argv_has "$w_pid" "$W/watch_241_v4.py"; then w_live=yes; fi
if [ "$early" = no ]; then
  records
  if is_held; then watch=held
  elif [ "$w_dir" = absent ]; then watch=absent
  elif [ "$w_dir" = bad ]; then watch=unreadable
  elif [ "$w_pid" = absent ]; then watch=no_pid
  elif [ "$w_pid" = bad ]; then
    watch=unreadable
    if [ "$watchers" = 0 ] && [ "$phase" != launched ]; then watch=gone; fi
  elif [ "$w_live" = yes ]; then watch=alive
  elif [ "$phase" = launched ]; then watch=done
  else watch=gone
  fi
  show
fi
w_stale=no
if [ "$w_live" = yes ]; then
  saved_at=$W/state.json
  there "$saved_at" || saved_at=$W/watch.pid
  if older "$saved_at" 2400; then w_stale=yes; fi
fi
echo "watch_stale=$w_stale"

smoke_left=no
if [ "$w_live" = no ]; then
  if there "$H/smoke" && ! open_dir "$H/smoke"; then smoke_left=unreadable; fi
  for s in b2 b3; do
    r=$H/smoke/my_r2_$s
    d=$r/code
    if there "$r" && ! open_dir "$r" && [ "$smoke_left" = no ]; then smoke_left=unreadable; fi
    there "$d" || continue
    pid_in "$d/job/job.pid"
    left=unreadable
    if argv_has "$pid" "$d/job_formal_local.py"; then
      left=yes
    elif [ "$pid" != absent ] && [ "$pid" != bad ]; then
      for c in $(pgrep -P "$pid"); do
        if argv_has "$c" "$d/*"; then left=yes; fi
      done
    fi
    if [ "$left" = unreadable ] && [ "$pid" != bad ]; then
      if [ "$smoke_tag" = "$s" ] && [ -n "$smoke_clean" ]; then
        if [ "$smoke_clean" = true ]; then left=no; fi
      elif ended_by_record "$d/job/terminal.json"; then
        left=no
      fi
    fi
    if [ "$left" = yes ]; then
      smoke_left=yes
    elif [ "$left" = unreadable ] && [ "$smoke_left" = no ]; then
      smoke_left=unreadable
    fi
  done
fi
echo "smoke_left=$smoke_left"

my_job=none
if there "$Y" && ! open_dir "$Y"; then
  my_job=unreadable
else
  pid_in "$Y/code/job/job.pid"
  case "$pid" in
    absent)
      # no PID file is normal only before the deployment, or while the live watcher's start script is still deploying
      if [ "$phase" = launched ] || { there "$Y/code" && [ "$w_live" = no ]; }; then my_job=unreadable; fi;;
    bad) my_job=unreadable;;
    *) if argv_has "$pid" "$Y/code/job_formal_local.py"; then my_job=alive; else my_job=gone; fi;;
  esac
fi
echo "my_job=$my_job"
if there "$Y/code/job/terminal.json"; then echo my_terminal=present; else echo my_terminal=absent; fi
my_stale=none
if there "$Y/runtime"; then
  my_log=$(find "$Y/runtime" -name step_log_rank0.jsonl 2>/dev/null)
  found_rc=$?
  my_log=${my_log%%$'\n'*}
  if [ -n "$my_log" ]; then
    my_stale=no
    if older "$my_log" 1800; then my_stale=yes; fi
  elif [ "$found_rc" != 0 ]; then
    my_stale=unreadable
  fi
fi
echo "my_stale=$my_stale"

# from here on as poll2_probe.sh
if grep -qa "job_formal_local" /proc/3011940/cmdline 2>/dev/null; then echo job=alive; else echo job=gone; fi
if grep -qa "mx_r2/code/train_entry" /proc/3012027/cmdline 2>/dev/null; then echo entry=alive; else echo entry=gone; fi
if [ -e $X/code/job/terminal.json ]; then echo terminal=present; else echo terminal=absent; fi
SL=$(find $X/runtime -name step_log_rank0.jsonl | head -n 1)
echo "steps=$(wc -l < "$SL")"
a=$(( now - $(stat -c %Y "$SL") ))
if [ "$a" -gt 1800 ]; then echo "steps_stale=yes"; else echo "steps_stale=no"; fi
echo "step_log_age_s=$a"
if [ -e $Y/code ]; then echo my_deployed=yes; else echo my_deployed=no; fi
f=$(df -B1 --output=avail /mnt/evo | tail -n 1 | tr -d ' ')
if [ "$f" -lt 50000000000 ]; then echo evo_low=yes; else echo evo_low=no; fi
echo "evo_free=$f"
echo probe_end
x