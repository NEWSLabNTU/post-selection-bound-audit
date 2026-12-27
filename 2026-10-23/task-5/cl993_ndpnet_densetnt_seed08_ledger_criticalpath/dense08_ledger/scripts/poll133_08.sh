nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only poll of 133 GPU0 and disk for the DenseTNT 08 ledger (dense08_ledger/tools/wait08.py). No signal, no write.
echo "NOW $(date -Is)"
echo "APPS_BEGIN"; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader; echo "APPS_END"
echo "MTR_PID $(ps -o pid=,etime=,args= -p 3777192 | cut -c1-160)"
echo "AVAIL $(df -B1 --output=avail /mnt/p5plus | tail -1 | tr -d ' ')"
