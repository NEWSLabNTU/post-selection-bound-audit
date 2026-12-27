set -u
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "READ $(date -Iseconds)"; cat pad_job.log; tail -n 1 pad/PAD.txt | cut -c1-300; wc -l pad/PAD.txt; tail -n 4 job.log | cut -c1-300; tail -n 2 $X/run_s06/queue.log | cut -c1-200; tail -n 1 $X/run_s06/logs/06_order_certificate_01.log | cut -c1-300; head -n 3 $X/run_s06/STOP_ALL | cut -c1-900; tail -n 4 $X/run_s06_gpu1b/queue.log | cut -c1-300
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
if grep -q '^PAD_END' pad/PAD.txt; then echo "SHA $(sha256sum < pad/PAD.txt)"; echo PAD_B64; xz -9 -c pad/PAD.txt | base32 -w 120; echo PAD_B64_END; fi; echo "READ_END $(date -Iseconds)"
