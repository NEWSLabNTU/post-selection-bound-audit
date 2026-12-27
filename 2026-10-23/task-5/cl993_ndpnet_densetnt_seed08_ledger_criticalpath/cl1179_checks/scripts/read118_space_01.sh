nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: free space on /mnt/renegade six times in 50 s, and what my own folders hold there
for i in 1 2 3 4 5 6; do echo "$(date -Is) $(df -B1 --output=avail /mnt/renegade | tail -1)"; sleep 10; done
du -sb /mnt/renegade/thsxw/cl1148_ctrain /mnt/renegade/thsxw/cl1148_ctrain/*; grep "free" /home/thsxw/cl1148_ctrain/full.log | tail -4; ls -la --time-style=full-iso /mnt/renegade | cut -c1-140
