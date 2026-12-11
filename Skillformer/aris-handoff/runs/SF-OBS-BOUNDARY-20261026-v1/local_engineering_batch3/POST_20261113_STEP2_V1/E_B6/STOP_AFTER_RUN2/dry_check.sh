MARK='a4_s2e_b99548f5_b6:1:ac1543abfd1e6a006b91533f042fcb2e'
SPEC='/home/thsxw/skillformer_obs_boundary_v1/a4_s2e_b99548f5_b6/task_spec.json'
for p in $(pgrep -u thsxw -f 'a4_remote_stage_v20.py (batch|run-one)'); do
  c=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null)
  case "$c" in *"--spec $SPEC "*) s=spec_ok;; *) s=other;; esac
  idx=$(echo "$c" | sed -n 's/.* --index \([0-9][0-9]*\) .*/\1/p')
  grep -qaF "$MARK" /proc/$p/environ 2>/dev/null && m=marker_ok || m=NO_MARKER
  echo "pid=$p $s idx=${idx:-none} $m pgid=$(ps -o pgid= -p $p | tr -d ' ') role=$(echo "$c" | grep -o 'v20.py [a-z-]*')"
done
