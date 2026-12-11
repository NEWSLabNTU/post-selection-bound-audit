"""Write deploy_b2/s1b_add_builder_r2.sh: add build_womd_inputs_r2.py to the existing 241 task root (new file only) and
launch the CPU input build into inputs_r2 (tooling, PC). Scans the result with ssh_log.py's own DENY/RM rules.

usage: python -B make_deploy_builder_r2.py
"""
import base64
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
sys.path.insert(0, str(T5 / 'cl131_post_seed2_tools/phase_b'))
import ssh_log  # noqa: E402

SRC = HERE / 'derived/build_womd_inputs_r2.py'
OUT = HERE / 'deploy_b2'

HEAD = r'''set -u
# CL829 WOMD label-free throughput prep, step 1b: add build_womd_inputs_r2.py (supersedes build_womd_inputs.py, whose
# inputs_r1 build failed 796 windows on cache identity None; probe 05 #6144) to the existing task root as a NEW file and
# launch the CPU input build into inputs_r2. inputs_r1 and every existing file stay untouched. CPU only.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241/throughput06_20261206
cd "$R" || { echo "STOP: task root absent"; exit 0; }
FREE=$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES=$FREE MARGIN=53687091200"
if [ "$FREE" -lt 53687091200 ]; then echo "STOP: /home free space below the 50 GiB margin"; exit 0; fi
for d in code/derived/build_womd_inputs_r2.py inputs_r2 run_build_r2.sh logs/build_r2.log; do
  if [ -e "$d" ]; then echo "STOP: $d already exists"; exit 0; fi
done
base64 -d > code/derived/build_womd_inputs_r2.py <<'CL829_WOMD_B64'
'''

TAIL = r'''CL829_WOMD_B64
GOT=$(sha256sum code/derived/build_womd_inputs_r2.py | cut -d' ' -f1)
echo "BUILDER_R2_SHA256 $GOT"
if [ "$GOT" != "__SHA__" ]; then echo "STOP: builder r2 SHA differs"; exit 0; fi
cat > run_build_r2.sh <<'CL829_WOMD_RUN'
set -u
cd /home/thsxw/mtr_formal_241/throughput06_20261206
echo "BUILD_START $(date -Iseconds) pid=$$"
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B code/derived/build_womd_inputs_r2.py --cache /mnt/evo/thsxw/womd_eval/formal_v1/cache --h5-dir /home/thsxw/cl722_supp06_20261129/eval_history_map --out inputs_r2 --formal-action-target 960000
echo "BUILD_EXIT $? $(date -Iseconds)"
CL829_WOMD_RUN
echo "RUN_BUILD_SHA256 $(sha256sum run_build_r2.sh | cut -d' ' -f1)"
nohup setsid bash run_build_r2.sh > logs/build_r2.log 2>&1 < /dev/null &
echo "BUILD_LAUNCHED pid=$!"
sleep 5
cat logs/build_r2.log
echo DEPLOY_B2_END
'''


def main():
    data = SRC.read_bytes()
    if b'\r' in data:
        raise SystemExit('CR in builder')
    digest = hashlib.sha256(data).hexdigest()
    b64 = base64.encodebytes(data).decode('ascii')
    script = HEAD + b64 + TAIL.replace('__SHA__', digest)
    OUT.mkdir(exist_ok=False)
    path = OUT / 's1b_add_builder_r2.sh'
    path.write_bytes(script.encode('utf-8'))
    deny = [m.group(0) for m in ssh_log.DENY.finditer(script)]
    rm = ssh_log.RM.findall(script)
    print('builder_r2', digest)
    print('s1b', hashlib.sha256(script.encode('utf-8')).hexdigest(), path)
    print('deny', deny, 'rm', rm)


if __name__ == '__main__':
    main()
