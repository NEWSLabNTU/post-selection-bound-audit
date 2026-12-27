# Research 11, 2026-12-25: progress of research 11's own jobs on 241, read-only.  Prints: the old deepen-run chunk
# file sizes (bytes only) for a size estimate; the number of lines written so far in each new B-ledger chunk file (each
# line after the header is one window, so this is a window counter, not a value); for each whole-file digest job, the
# read offset of the file it is hashing (/proc/PID/fdinfo) and that file's size.
set -u
echo "STEP host $(date '+%F %T %z')"
for M in densetnt ndpnet; do
  for F in /home/thsxw/cl1329_deep_1225/out/$M/chunk_*_of_8.tsv; do
    [ -f "$F" ] && echo "OLD $M $(basename "$F") $(stat -c %s "$F")"
  done
done
for F in /home/thsxw/cl1329_deep_1225/sec2/dtb02/out/densetnt/chunk_*_of_8.tsv; do
  [ -f "$F" ] && echo "NEW $(basename "$F") lines $(wc -l < "$F") bytes $(stat -c %s "$F")"
done
for P in $(pgrep -u thsxw -f '^sha256sum /home/thsxw/womd_recv_v1/densetnt'); do
  for FD in /proc/$P/fd/*; do
    T=$(readlink "$FD")
    case "$T" in
      /home/thsxw/womd_recv_v1/densetnt*first30.bin)
        echo "HASH $P $T pos $(awk '/^pos/{print $2}' /proc/$P/fdinfo/$(basename "$FD")) size $(stat -c %s "$T")" ;;
    esac
  done
done
date '+DATE %F %T %z'
