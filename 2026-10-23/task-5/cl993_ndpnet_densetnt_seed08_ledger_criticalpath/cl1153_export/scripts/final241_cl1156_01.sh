nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1156 on 241, read only: the landing log, the final mark, the landed files and free space.
D=/home/thsxw/womd_recv_v1/densetnt; W=/home/thsxw/womd_recv_v1/cl1156_work; echo "NOW $(date -Is)"; df -B1 --output=avail,target /home; ls -la $D $W $W/receipts; echo "== job.log"; cat $W/job.log; echo "== LANDED_CL1156.json"; cat $D/LANDED_CL1156.json; echo; sha256sum $D/LANDED_CL1156.json $W/job.log $D/*.json $D/*.jsonl; tmux ls
