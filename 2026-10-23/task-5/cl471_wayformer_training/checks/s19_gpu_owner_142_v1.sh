# CL565 period: read-only on 142.  Who owns the compute processes on the GPUs (owner only: no command line, no file content of others),
# and the free space of /home and /tmp3.  Prints only.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do
  echo "COMPUTE pid=$p owner=$(ps -o user= -p "$p" 2> /dev/null | tr -d ' ')"
done
echo "AVAIL /home $(df -B1 --output=avail /home | tail -n 1 | tr -d ' ')"
echo "AVAIL /tmp3 $(df -B1 --output=avail /tmp3 | tail -n 1 | tr -d ' ')"
echo END_GPU_OWNER
