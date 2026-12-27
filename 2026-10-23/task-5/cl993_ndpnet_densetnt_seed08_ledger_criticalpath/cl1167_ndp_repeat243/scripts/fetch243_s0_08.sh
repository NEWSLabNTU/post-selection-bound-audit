nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1167 section 2, CL1179 section 4: the S0 rows of both passes of seed 20261008 of the repeat on 243 and the results of the comparisons, read only, printed as base64. No labels.
R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; cd $R; date -Is; tail -2 after/after.log | cut -c1-200; F="runs/a_20261008_p1_t1/S0_0.sqlite runs/a_20261008_p2_t1/S0_0.sqlite checks/a_20261008.json after/formal_20261008_p1.jsonl after/formal_20261008_p2.jsonl $(ls checks/formal_20261008_p[12].json after/formal_20261008_p[12].json 2>/dev/null)"
for f in $F; do echo "SHA $(sha256sum $f)"; done; for f in $F; do echo "FILE $f"; gzip -c $f | base64 -w 1000000; echo "ENDFILE"; done; date -Is
