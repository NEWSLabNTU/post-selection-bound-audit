# Research 11, 2026-12-25: state of research 11's two whole-file digest jobs on 241, read-only.  For each such job:
# PID, parent PID, state, elapsed time, I/O class, and the read offset and size of the file it is hashing.
set -u
echo "STEP host $(date '+%F %T %z')"
for P in $(pgrep -u thsxw -f '^sha256sum /home/thsxw/womd_recv_v1/densetnt'); do
  echo "PS $(ps -o pid=,ppid=,stat=,etime= -p "$P") IO $(ionice -p "$P" 2>&1)"
  for FD in /proc/$P/fd/*; do
    T=$(readlink "$FD")
    case "$T" in
      /home/thsxw/womd_recv_v1/densetnt*first30.bin)
        echo "HASH $P $T pos $(awk '/^pos/{print $2}' /proc/$P/fdinfo/$(basename "$FD")) size $(stat -c %s "$T")" ;;
    esac
  done
done
echo "COUNT $(pgrep -u thsxw -fc '^sha256sum /home/thsxw/womd_recv_v1/densetnt')"
date '+DATE %F %T %z'
