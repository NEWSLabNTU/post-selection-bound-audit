# Research 11, 2026-12-25: move research 11's own two whole-file digest jobs (hash_01, hash_02, started from
# sec2_look_03.sh and sec2_hash_04.sh) and their parent loops to the idle I/O class, so that they yield the disk to the
# section-2 pass and section 3.  Only processes owned by thsxw whose command line is the sha256sum of a
# /home/thsxw/womd_recv_v1/densetnt*/densetnt_2026100?_first30.bin file, or whose child is one, are touched.  Nothing is
# stopped, nothing is written.
set -u
echo "STEP host $(date '+%F %T %z')"
for P in $(pgrep -u thsxw -f '^sha256sum /home/thsxw/womd_recv_v1/densetnt'); do
  A=$(tr '\0' ' ' < /proc/$P/cmdline)
  PP=$(awk '{print $4}' /proc/$P/stat)
  PA=$(tr '\0' ' ' < /proc/$PP/cmdline | cut -c1-120)
  PU=$(stat -c %U /proc/$PP)
  echo "JOB $P [$A] parent $PP $PU [$PA]"
  case "$A" in
    "sha256sum /home/thsxw/womd_recv_v1/densetnt/densetnt_2026100"[678]"_first30.bin "|\
    "sha256sum /home/thsxw/womd_recv_v1/densetnt_b_cl1308/densetnt_2026100"[678]"_first30.bin ") ;;
    *) echo "SKIP $P command"; continue ;;
  esac
  ionice -c3 -p "$P" && echo "IDLE $P $(ionice -p "$P")"
  if [ "$PU" = thsxw ]; then ionice -c3 -p "$PP" && echo "IDLE parent $PP $(ionice -p "$PP")"; fi
done
date '+DATE %F %T %z'
