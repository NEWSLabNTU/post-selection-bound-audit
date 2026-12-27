nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1179 section 4: the per-window differences of 243's repeat against its formal ledgers, read only, printed as base64 when the follow-up has ended. No labels.
R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; cd $R; date -Is; grep -E "^20|^PER_WINDOW" after/after.log | tail -14 | cut -c1-260; ls -la after | cut -c1-120; grep -E "RATE|SHARD|GATE|WAIT" /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/job_N1.log | tail -5 | cut -c1-260; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
grep -q "AFTER_END" after/after.log || { echo NOT_ENDED; exit 0; }
F=$(ls after/formal_*_p[12].jsonl); for f in $F; do echo "SHA $(sha256sum $f)"; done; for f in $F; do echo "FILE $f"; gzip -c $f | base64 -w 1000000; echo "ENDFILE"; done; date -Is
