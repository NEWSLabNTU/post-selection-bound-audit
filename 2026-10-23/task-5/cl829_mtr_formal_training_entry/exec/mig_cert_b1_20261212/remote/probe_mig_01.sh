nvidia-smi -L
date +%Y-%m-%dT%H:%M:%S%:z
nproc
free -g | head -2
uptime
echo "== GPU0 compute apps"
nvidia-smi -i GPU-d675772b-2b14-5155-8855-14786b425f58 --query-compute-apps=pid,used_memory --format=csv,noheader
R=/tmp3/thsxw_mtr_formal/throughput06_20261206
echo "== a1 shards"
ls -la $R/run_a1/formal/w $R/run_a1/certificate/w
sha256sum $R/run_a1/formal/w/*r0000.npz $R/run_a1/certificate/w/*r0000.npz
echo "== name use"
ls -d $R/tree_5 $R/launch_b1 $R/run_b1 2>&1
ls $R
df -B1 /tmp3 | tail -1
echo PROBE_MIG_DONE
