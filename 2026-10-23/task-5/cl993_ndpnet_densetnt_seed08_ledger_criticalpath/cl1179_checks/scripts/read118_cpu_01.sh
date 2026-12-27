nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: the CPU checks' log, then the two long jobs
cat /home/thsxw/cl1148_ctrain/cl1179/cpu.log; wc -l /home/thsxw/cl1148_ctrain/cl1179/cap/*.jsonl; cat /home/thsxw/cl1148_ctrain/cl1179/reference.log | tail -12
O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1/pred; for s in 20261006 20261007 20261008; do echo "ndpnet $s roots $(ls $O/ndpnet/$s/*.npz | wc -l)"; done; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-160; df -B1 --output=avail,target / /mnt/renegade; date -Is
