set -u
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "READ $(date -Iseconds)"; grep -E 'PQ_|ZQ_|JOB_' job.log | cut -c1-700; echo CHECK_B64; base32 -w 120 run/CHECK_PASS.json; echo CHECK_B64_END; sha256sum run/CHECK_PASS.json run/check/HOST_CHECK_formal_241p0.json run/check/zero32_241p0_01/ZERO32_RESULT.json
ls -t run/gpu_samples.jsonl && tail -n 4 run/gpu_samples.jsonl | cut -c1-400; wc -l pad/PAD.txt; cat pad_job.log | cut -c1-200; tail -n 1 $X/run_s06/logs/06_order_certificate_01.log | cut -c1-300; echo "READ_END $(date -Iseconds)"
