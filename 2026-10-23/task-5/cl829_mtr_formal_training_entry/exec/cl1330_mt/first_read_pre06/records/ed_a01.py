"""a01_look.sh without files of its own on the server. Usage: ed_a01.py <script>"""
import sys
p = sys.argv[1]
t = open(p, encoding='utf-8').read()
for old, new in (
        ("/proc/diskstats > /dev/shm/thsxw_d1.$$; sleep 10\n", "/proc/diskstats)\nsleep 10\n"),
        ("awk '$3 ~ /^(nvme[0-9]n[0-9]|sd[a-z])$/ {print $3,$6,$10,$13}' /proc/diskstats)", "D1=$(awk '$3 ~ /^(nvme[0-9]n[0-9]|sd[a-z])$/ {print $3,$6,$10,$13}' /proc/diskstats)"),
        ("| paste /dev/shm/thsxw_d1.$$ -", "| paste <(echo \"$D1\") -"),
        ("cat > /dev/shm/bands_a01.$$.py <<'PY'\n", "cat > /dev/null <<'NOTHING'\nNOTHING\ntaskset -c 9 nice -n 19 env OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - <<'PY'\n"),
        ("\nPY\ntaskset -c 9 nice -n 19 env OPENBLAS_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s /dev/shm/bands_a01.$$.py\n", "\nPY\n")):
    assert t.count(old) == 1, old
    t = t.replace(old, new)
assert '/dev/shm' not in t
open(p, 'w', encoding='utf-8', newline='\n').write(t)
