set -eu
date -u +%FT%TZ
for f in started.json sha256sum.pid sha256sum.out result.json worker.out; do
  printf '
=== %s ===
' "$f"
  if [ -f /mnt/wd/thsxw/cl204_check/"$f" ]; then cat /mnt/wd/thsxw/cl204_check/"$f"; else printf 'NOT_PRESENT
'; fi
done
