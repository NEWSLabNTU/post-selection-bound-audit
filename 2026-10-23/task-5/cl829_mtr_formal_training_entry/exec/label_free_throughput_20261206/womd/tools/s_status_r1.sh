set -u
# CL829 WOMD throughput prep: read-only status (no writes, no signals).
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "NO_ROOT"; exit 0; }
ls -la
echo "== build log"; tail -5 logs/build_r1.log 2>/dev/null
echo "== dry log"; tail -40 logs/dry_r1.log 2>/dev/null
echo "== build receipt"; cat inputs_r1/BUILD_RECEIPT.json 2>/dev/null
echo "== sizes"; du -sh inputs_r1 dry_format_r1 dry_synth_r1 2>/dev/null
echo "== own processes"; ps -o pid,etime,args -u thsxw | grep -E 'build_womd_inputs|womd_throughput|verify_throughput' | grep -v grep
df -h /home/thsxw/mtr_formal_241
echo STATUS_END
