# Read-only: which interpreters on 118 carry a recent torch together with numpy.
set +e
for p in $(find /home/thsxw /mnt -maxdepth 6 -type f \( -name python3 -o -name python \) -path '*/bin/*' 2>/dev/null | head -n 40); do
  timeout 60 "$p" -I -B /home/thsxw/k11_k6sim/envcheck.py 2>/dev/null || echo "$p no numpy or failed"
done
find /home/thsxw /mnt -maxdepth 6 -type l \( -name python3 -o -name python \) -path '*/bin/*' 2>/dev/null | head -n 40
cat /proc/loadavg
exit 0
