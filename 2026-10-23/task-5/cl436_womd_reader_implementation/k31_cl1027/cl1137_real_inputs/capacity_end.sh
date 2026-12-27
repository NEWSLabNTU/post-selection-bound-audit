set -eu
cd /mnt/evo/thsxw/cl1137_reader_real_inputs
date -Is
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import shutil,os
for p in ['k31_a.jsonl','k31_b.jsonl','inputs/native_history_stream_v1.tar','inputs/native_history_stream_v1.tar.partial02']:
    s=os.stat(p)
    print(p,s.st_size,s.st_blocks*512)
free=shutil.disk_usage('.').free
print('final_free',free,'expected_at_least',71*2**30,'sufficient',free>=71*2**30)
PY
