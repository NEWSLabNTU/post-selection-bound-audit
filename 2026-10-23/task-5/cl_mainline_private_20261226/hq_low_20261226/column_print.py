from pathlib import Path
import sys
print(sys.version)
for p in ["cl182_seed1_scoring_store_b6/results/r241/posthoc/s1/cl155_A/out/T4_A4_cross_metric.csv","cl155_seed2_posthoc_analyses/results/out/T4_A4_cross_metric.csv","cl169_seed3_posthoc_replication/results/s3/cl155_A/out/T4_A4_cross_metric.csv","cl_mainline_private_20261226/hq_low_20261226/bounds.py"]:
    rows=Path(p).read_text(encoding='utf-8-sig').splitlines()
    print(p)
    for n,s in enumerate(rows,1):
        if (p.endswith('.csv') and n in [1,20,21]) or (p.endswith('.py') and 't[19]' in s):print(n,s)