nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148, read-only: the source lines of _get_agents and get_agents, in order, from cython's comments. Writes nothing.
F=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03/utils_cython.c
/home/thsxw/cl820/cl823/venv/bin/python -B - "$F" <<'PY'
import re, sys
t = open(sys.argv[1], encoding='utf-8', errors='replace').read()
lines = {}
for m in re.finditer(r'/\* "([^"]+)":(\d+)\n(.*?)\*/', t, re.S):
    f, n, body = m.group(1), int(m.group(2)), m.group(3).split('\n')
    if not f.endswith('utils_cython.pyx'): continue
    k = [i for i, x in enumerate(body) if '<<<<<<<' in x]
    if not k: continue
    for i, x in enumerate(body):
        if x.startswith(' *'): lines.setdefault(n + i - k[0], re.sub(r'\s*# <<<+\s*$', '', x[2:].rstrip()))
for n in sorted(lines):
    if 415 <= n <= 640: print(n, lines[n])
PY
