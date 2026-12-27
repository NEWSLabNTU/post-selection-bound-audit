nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# read only: both cards, both jobs, space
echo "NOW $(date -Is)"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader; df -B1 --output=avail,target / /mnt/renegade; tail -2 /home/thsxw/cl1148_ctrain/full.log; tail -1 /home/thsxw/cl1148_ctrain/logs_full/forward_ndpnet.1.log | cut -c1-120
O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1/pred; for s in 20261006 20261007 20261008; do echo "ndpnet $s roots $(ls $O/ndpnet/$s/*.npz | wc -l) of 100"; done
D=/home/thsxw/dense_main118_20261214; tail -3 $D/job.log | cut -c1-200; for f in $D/runs/20261006_s0*_a1/timing.jsonl; do echo "$f $(wc -l < $f)"; done; ls $D/done; tmux ls; findmnt -no SOURCE,FSTYPE,TARGET /home/thsxw/labdrive_home | sed 's/^[^ ]*@/(account)@/'
