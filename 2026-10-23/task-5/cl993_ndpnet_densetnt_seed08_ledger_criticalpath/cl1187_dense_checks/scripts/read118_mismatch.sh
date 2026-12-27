nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: what the mismatch is
J=/home/thsxw/dense_checks118_20261214; date -Is; grep -v " RATE " $J/job.log | tail -40 | cut -c1-260; ls -la $J | head -40; cat $J/MISMATCH; ls -d $J/*/ ; find $J -path '*c003*' -maxdepth 4 | head -40; for f in $(find $J -path '*c003*kd*' -name '*.log' -o -path '*c003*kd*' -name '*.txt' | head -4); do echo "== $f"; tail -40 $f | cut -c1-900; done
