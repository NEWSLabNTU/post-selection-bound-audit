nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 w1r2: read-only summary of the GATE_K receipt and pseudo start.
T=/home/thsxw/cl131/cl308_womd_noise_w1; W=$T/work; S=$W/status
date -Ins
tail -n 5 "$S/stages.log"; cat "$S/k.rc"
sha256sum $W/gates/GATE_K.json
python3 - <<'PY'
import json
d=json.load(open('/home/thsxw/cl131/cl308_womd_noise_w1/work/gates/GATE_K.json'))
print({k:d.get(k) for k in ('passed','seconds','rows_ok','aligned_ok','zero_count_ok','n2_kinds_ok','failures','started')})
print('fail_samples', d.get('fail_samples')[:3])
print('roster_totals', d.get('roster_totals'))
print('partitions', {k:(v.get('seconds'),v.get('restart_test')) for k,v in d['partition_stats'].items()})
c=d['counts']; print('counts', {k:c[k] for k in sorted(c) if k.startswith(('K_rows','K_aligned','K_zero','K_kind'))})
print('other counts', {k:v for k,v in c.items() if not k.startswith(('K_rows','K_aligned','K_zero','K_kind'))})
PY
tail -n 3 $W/logs/pseudo.log | cut -c1-300
for p in $(pgrep -u thsxw -f "python -I -B $T/code/cl308_"); do echo "ionice $p $(cat /proc/$p/comm): $(ionice -p $p)"; done
du -sb $W/ktest
echo === end
