# Local rehearsal of poll2_verdict.sh on stand-in probe outputs; expected verdicts are written here, before the run.
set -u
set -C
D=$(cd "$(dirname "$0")" && pwd)
S=$D/records/poll2_standins
mkdir "$S" || { echo "STOP: standins exist"; exit 3; }
good() { printf '%s\n' job=alive entry=alive terminal=absent steps=1 steps_stale=no watchers=0 my_deployed=no evo_low=no probe_end; }
pass=0; fail=0
one() {  # name, expected first word, field to replace, replacement
  f=$S/$1.txt
  good | sed "s/^$3\$/$4/" > "$f"
  got=$(bash "$D/poll2_verdict.sh" "$f" | cut -d' ' -f1)
  if [ "$got" = "$2" ]; then pass=$((pass+1)); else fail=$((fail+1)); fi
  echo "case=$1 expected=$2 got=$got"
}
one healthy       ok         none none
one job_gone      attention  job=alive job=gone
one entry_gone    attention  entry=alive entry=gone
one end_record    attention  terminal=absent terminal=present
one stale_30min   attention  steps_stale=no steps_stale=yes
one watcher_back  attention  watchers=0 watchers=1
one my_deployed   attention  my_deployed=no my_deployed=yes
one evo_low       attention  evo_low=no evo_low=yes
one cut_output    incomplete probe_end cut
echo "POLL_REHEARSAL pass=$pass fail=$fail"
[ "$fail" = 0 ]
