nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /home/thsxw/cl829_mtr_scoring/rehearsal_s06
ls | head -60
ls normal.primary normal.primary/formal
sha256sum normal.primary/formal/RECEIPT.json
df -h --output=avail /home/thsxw | tail -1
uptime
