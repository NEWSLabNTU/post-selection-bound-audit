# usage: bash poll2_verdict.sh PROBE_OUTPUT -> prints ok, attention or incomplete
f=$1
grep -q '^probe_end$' "$f" || { echo incomplete; exit 0; }
for want in job=alive entry=alive terminal=absent steps_stale=no watchers=0 my_deployed=no evo_low=no; do
  grep -qx "$want" "$f" || { echo "attention (expected $want)"; exit 0; }
done
echo ok
