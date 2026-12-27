W=/home/thsxw/cl131/cl1005_multiobj/womd
date -Iseconds
echo "== my processes"; ps -u thsxw -o pid,ppid,lstart,args | grep -e cl1005_multiobj -e run_free_v1 -e wmo_ -e diag_layout | grep -v grep | cut -c1-200
echo "== v1 waiter"; ls -la $W; ls -la $W/free_v1 2>/dev/null; for f in $W/v1/*.log $W/*.log; do echo "-- $f"; tail -3 $f | cut -c1-200; done
echo "== card"; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader -i 0
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader -i 0); do ps -o pid=,user:16=,lstart=,args= -p $p | cut -c1-170; done
echo "== digests"; cd $W; sha256sum chain_v3.sh chain_v3.log cfg_free_v3/* free_v3/* diag_free_v3/* diag_free_v3_r2/* v3/deploy.tar
df -h /home /mnt/evo | tail -2
echo "== FREE"; base64 -w0 free_v3/FREE.json; echo; echo "== DIAG"; base64 -w0 diag_free_v3_r2/DIAG.json; echo; echo "== CHAIN"; base64 -w0 chain_v3.log; echo
echo "=== state end"
