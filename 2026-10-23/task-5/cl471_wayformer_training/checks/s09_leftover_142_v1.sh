# CL522: read-only look at our own leftover run_dual process on 142.  Writes nothing, touches no process.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
S=/tmp3/thsxw_wf/pilot2/code/run_dual.sh
echo "### script"
sha256sum $S
cat -n $S
echo "### processes"
for p in $(pgrep -u thsxw -f '[p]ilot2/code/run_dual[.]sh'); do
  echo "## pid $p"
  ps -o pid,ppid,sid,stat,lstart,etime,args -p $p
  echo "cwd $(readlink /proc/$p/cwd)"
  for n in 0 1 2; do echo "fd$n $(readlink /proc/$p/fd/$n)"; done
  echo "children: $(pgrep -P $p | tr '\n' ' ')"
  o=$(readlink /proc/$p/fd/1)
  case "$o" in /tmp3/thsxw_wf/*|/home/thsxw/*) echo "-- tail of $o"; tail -n 15 "$o";; esac
done
echo "### pilot2 directory, newest first"
ls -lt --time-style=long-iso /tmp3/thsxw_wf/pilot2 | head -30
ls -lt --time-style=long-iso /tmp3/thsxw_wf/pilot2/code | head -20
echo "END_LEFTOVER"
