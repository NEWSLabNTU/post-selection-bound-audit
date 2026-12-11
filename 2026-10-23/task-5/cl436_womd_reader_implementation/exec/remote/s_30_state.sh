for p in $(pgrep -u thsxw -f "womdr.entry --config /home/thsxw/cl436_womd_reader/harness_10"); do
  echo "== pid $p"; grep -E "^(State|VmRSS)" /proc/$p/status; cat /proc/$p/wchan; echo; cat /proc/$p/io 2>/dev/null | head -4
  ls -l /proc/$p/fd 2>/dev/null | awk '{print $NF}' | grep -v "^/dev\|pipe\|socket" | head -10
  tr '\0' ' ' < /proc/$p/cmdline | cut -c1-300; echo
done
p=$(pgrep -u thsxw -f "standin.harness --root /home/thsxw/cl436_womd_reader/harness_10"); echo "== harness pid $p"; grep State /proc/$p/status
ls -la /home/thsxw/cl436_womd_reader/harness_10/base/run/seed/ /home/thsxw/cl436_womd_reader/harness_10/base/run/run/ 2>&1 | head -20
cat /home/thsxw/cl436_womd_reader/harness_10/base/run/run/STOP.json 2>/dev/null
uptime; cat /proc/pressure/io 2>/dev/null
