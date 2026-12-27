# Read-only, narrow: interpreters under the usual env roots on 118, with numpy and torch versions.
set +e
echo "own find still running:"; pgrep -u "$(id -u)" -a find || echo none
for p in /home/thsxw/*/bin/python /home/thsxw/*/envs/*/bin/python /home/thsxw/*/*/envs/*/bin/python \
         /home/thsxw/*/*/*/envs/*/bin/python /home/thsxw/*/venv/bin/python /home/thsxw/*/*/venv/bin/python \
         /home/thsxw/*/.venv/bin/python /mnt/*/thsxw/*/bin/python /mnt/*/thsxw/*/envs/*/bin/python \
         /mnt/*/thsxw/*/*/envs/*/bin/python /mnt/*/thsxw/*/*/*/envs/*/bin/python /mnt/*/thsxw/*/venv/bin/python; do
  test -x "$p" || continue
  timeout 90 "$p" -I -B /home/thsxw/k11_k6sim/envcheck.py 2>/dev/null || echo "$p no numpy or failed"
done
ls /mnt 2>/dev/null | head -n 20
cat /proc/loadavg
exit 0
