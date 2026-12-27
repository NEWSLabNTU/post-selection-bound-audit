. /home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh
cd /home/thsxw/cl131/cl1005_multiobj/womd/v4
date -Iseconds
while :; do F=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0); [ "$F" -ge 8192 ] && break; sleep 30; done
echo "$(date -Iseconds) card free_mib=$F"
ionice -c2 -n7 nice -n 19 python -B rehearse/rehearse.py /home/thsxw/cl131/cl1005_multiobj/womd/cfg_v4 /home/thsxw/cl131/cl1005_multiobj/womd/rehearsal_v4_child_b child; echo "$(date -Iseconds) child_b rc=$?"
