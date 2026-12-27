date -Iseconds
W=/home/thsxw/cl131/cl1005_multiobj/womd
grep -n '"stage0_code"\|"pythonpath"\|unitraj' $W/cfg_v4/config_real.json $W/v4/env.sh | cut -c1-260
. $W/v4/env.sh; cd $W/v4
python -B - <<'PY'
import importlib.util, hashlib, inspect, re
s = importlib.util.find_spec('unitraj')
root = list(s.submodule_search_locations)[0]
print('unitraj', root)
for n in ('datasets/common_utils.py', 'datasets/base_dataset.py'):
    b = open(root + '/' + n, 'rb').read(); L = b.decode().splitlines()
    print('##', n, hashlib.sha256(b).hexdigest())
    for i, l in enumerate(L):
        if 'find_true_segments' in l:
            a, z = (max(0, i - 4), i + 14) if 'def ' in l else (max(0, i - 45), i + 12)
            for j in range(a, min(z, len(L))): print(j + 1, L[j][:170])
PY
grep -rn "find_true_segments" /home/thsxw/cl131/cl196_womd_stage0 --include=*.py | cut -c1-220
echo "=== end"
