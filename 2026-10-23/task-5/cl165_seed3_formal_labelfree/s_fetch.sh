nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
C=/home/thsxw/cl131/formal_s20261008
cd $C
F="ledger/HEADER.json ledger/LEDGER.jsonl out/s5_ledger_shard_sha.txt out/s5_accept.json out/s5_ledger.rc out/s5_ledger_run1.time out/s5_ledger_run2.time out/s3_check.json out/s3_invariants.json out/s4_cmp403.json out/s2_code_dst_sha.txt t3/cl165_t3_summary.json t3/cl165_t3_per_input.csv t3/run.time ledger_run.sh"
sha256sum $F 1>&2
tar -cf - $F | base64 -w0
