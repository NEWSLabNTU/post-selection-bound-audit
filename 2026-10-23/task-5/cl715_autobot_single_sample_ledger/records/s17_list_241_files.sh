# CL715 s17: read-only listing of everything this task has written on 241 (for the report's file list with sizes). Writes nothing.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
du -sb $D
echo "files $(find $D -type f | wc -l)  dirs $(find $D -type d | wc -l)"
echo "==== entries to depth 3 (type, bytes, path)"
find $D -maxdepth 3 -printf '%y %s %p\n' | sort -k3
echo "==== directory totals to depth 3 (bytes, files)"
find $D -mindepth 1 -maxdepth 3 -type d | sort | while read d; do
  echo "$(du -sb "$d" | cut -f1) $(find "$d" -type f | wc -l) $d"
done
date -Iseconds
echo "=== end"
