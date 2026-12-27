# Research 11, 241, READ-ONLY: the administrative marks the closed a02 attempt left at its root
# (the same four that its own 'exit' and 'timing' control calls print). Nothing inside 'restricted'
# is opened; nothing is written, started or stopped. Also the host clock, for the PC clock offset.
set -u
R=/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02
date '+%Y-%m-%d %H:%M:%S %z'
date +%s.%N
for n in cache-time decision-time budget-close outer; do
  echo "== $n"
  stat -c '%s bytes, modified %y' $R/$n
  cat $R/$n
  echo
  sha256sum $R/$n | cut -c1-64
done
echo "== fault marks present?"
ls -d $R/fault $R/leg-fault $R/terminal-fault-a02 2>&1 | cut -c1-160
date +%s.%N
