# Read-only progress readout of NDPNet T1 rehearsal r01 on 241 (research 11, 2026-12-23).  Prints file names, sizes and
# times under admin/ and restricted/, the worker's peak and current memory, its I/O byte counters, and the shape of
# the worker's own stdout (child.txt): line count, size, time, and the last 8 lines with every digit replaced by '#'
# so no number of any kind is shown.  Writes nothing, stops nothing.
set -u
R=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r01
echo "== admin"
ls -l --time-style=+%H:%M:%S "$R/admin" 2>/dev/null | awk 'NR>1{print $5, $6, $7}'
echo "== restricted"
find "$R/restricted" -maxdepth 3 -printf '%y %s %TH:%TM:%TS %P\n' 2>/dev/null | head -40
echo "== journal"
ls -l --time-style=+%H:%M:%S "$R/journal" 2>/dev/null | awk 'NR>1{print $5, $6, $7}'
P=$(ps -eo pid,args | grep -F "$R/t1/t1_run.py" | grep -v grep | awk '{print $1}' | head -1)
echo "== worker ${P:-none}"
if [ -n "$P" ]; then
  grep -E '^(VmHWM|VmRSS|Threads):' "/proc/$P/status"
  grep -E '^(rchar|wchar|read_bytes|write_bytes):' "/proc/$P/io" 2>/dev/null
  ps -o etime=,time= -p "$P"
fi
echo "== child.txt"
C="$R/admin/child.txt"
echo "LINES $(wc -l < "$C") BYTES $(stat -c %s "$C") MTIME $(stat -c %y "$C")"
tail -n 8 "$C" | cut -c1-200 | tr '0-9' '#'
date '+DATE %F %T %z'
