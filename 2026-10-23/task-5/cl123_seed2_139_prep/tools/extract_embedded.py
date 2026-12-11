"""CL123: copy the Python program embedded (cat > ... <<'PY_EOF') in the CL119 / CL121 scripts to tools/orig/, unchanged, so the 139 versions
can be diffed against them.  python -B tools/extract_embedded.py"""
import hashlib
import os
import re

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T5 = os.path.dirname(HERE)
PAIRS = ((os.path.join(T5, 'cl119_readbench', 'tool', 'bench_241.sh'), 'bench_cl119.py'),
         (os.path.join(T5, 'cl121_trainspeed_241', 'tool', 'speed_241.sh'), 'speed_cl121.py'))
os.makedirs(os.path.join(HERE, 'tools', 'orig'), exist_ok=True)
for src, name in PAIRS:
    text = open(src, 'rb').read().decode('utf-8')
    body = re.search(r"<<'PY_EOF'\n(.*?)\nPY_EOF\n", text, re.S).group(1) + '\n'
    data = body.encode('utf-8')
    with open(os.path.join(HERE, 'tools', 'orig', name), 'xb') as handle:
        handle.write(data)
    print(hashlib.sha256(data).hexdigest(), name, len(data))
