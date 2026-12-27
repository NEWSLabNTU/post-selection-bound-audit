nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1153 section 3 item 2, read only on 241: free bytes of /home and /mnt/evo, and the lab share mount.
echo "NOW $(date -Is) $(hostname)"
df -B1 --output=source,size,used,avail,pcent,target /home /mnt/evo /home/thsxw/labdrive_home
df -i --output=iavail,target /home /mnt/evo
sleep 20; echo "NOW $(date -Is)"; df -B1 --output=avail,target /home /mnt/evo
