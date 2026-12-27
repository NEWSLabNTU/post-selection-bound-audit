# Read-only (research 11, 2026-12-25): sizes of the record files the section-4 run reads (names only, no contents) and
# the run's read counters, to estimate its remaining read time.
set -u
date '+DATE %F %T %z'
for R in /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1; do
  for S in 20261006 20261007 20261008; do
    stat -c "SIZE %s %n" "$R/restricted/$S/actions.jsonl"
  done
done
for S in 20261006 20261007 20261008; do
  stat -c "SIZE %s %n" /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed/$S/store_$S.npz
  stat -c "SIZE %s %n" /home/thsxw/WF-MAIN-CL1313-a01/WF-MAIN-CL1313-${S#202610}-a01/private/REDUCED.bin
done
P=2993384
[ -r /proc/$P/io ] && echo "P $P $(awk '/^(rchar|read_bytes)/{printf "%s=%s ", $1, $2}' /proc/$P/io)"
date '+DATE %F %T %z'
