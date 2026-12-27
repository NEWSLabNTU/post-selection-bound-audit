nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date '+%F %T'
cd /mnt/evo/thsxw/cl1344_60_b16/probe || exit 1
ls -la | grep beside_gone; cut -c1-500 beside_gone.txt | tail -60
R=base/beside_gone_01/root
echo "== admin"; find $R/admin -maxdepth 1 -type f -printf '%TT %s %f\n' | sort | cut -c1-120
echo "== lines of 07 and the starts"; for f in $R/admin/20261006_*.out $R/admin/20261007_*.out $R/admin/20261007_*.err; do echo "-- $f"; tail -6 "$f" | cut -c1-500; done
echo "== records"; find $R/records_2026* -type f -printf '%m %TT %s %P\n' | grep 'F_gain\|F_product\|C_product' | cut -c1-120
