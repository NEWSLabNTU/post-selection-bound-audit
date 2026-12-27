"""Write remote/check_split_241.sh: check_split_build.py on 241, against the delivered development inventory.  usage: python -B make_check_241.py DELIVERED_DIR INDEX_JSON"""
import hashlib
import sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent
b = (H / 'tools/check_split_build.py').read_bytes()
L = ['nvidia-smi --query-gpu=index,memory.used --format=csv,noheader', 'set -u', 'date -Is', 'cd /home/thsxw/cl829_mtr_input_split_r1', 'cp dev_all_stdout.txt dev_all/stdout.txt',
     "cat > check_split_build.py <<'EOF_C'", b.decode('utf-8').rstrip('\n'), 'EOF_C', "echo '%s  check_split_build.py' | sha256sum -c" % hashlib.sha256(b).hexdigest(),
     'sha256sum %s/WINDOWS.jsonl dev_all/WINDOWS.jsonl dev_all/RECEIPT.json' % sys.argv[1], 'wc -c dev_all_stderr.txt',
     'nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B check_split_build.py dev_all %s/WINDOWS.jsonl %s --selftest' % (sys.argv[1], sys.argv[2]), 'echo RC $?', 'date -Is']
out = H / 'remote/check_split_241.sh'
if out.exists():
    raise SystemExit('exists')
out.write_bytes(('\n'.join(L) + '\n').encode('utf-8'))
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
