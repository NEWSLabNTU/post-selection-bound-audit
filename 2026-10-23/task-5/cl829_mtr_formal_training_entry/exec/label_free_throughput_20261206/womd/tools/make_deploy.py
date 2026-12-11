"""Build the 241 deploy script for the CL829 WOMD throughput prep (deterministic tar.xz of the code mirror, base64 inline).

usage: python -B make_deploy.py NEW_DIR
Writes NEW_DIR/{code.tar.xz, CODE_SUMS.txt, s1_deploy_build.sh, MAKE_DEPLOY.json}. The deploy script, when sent through
ssh_log.py: nvidia-smi first; df gate (50 GiB on /home); creates the new task root (refuses if it exists); unpacks and
checks the code; launches the input builder detached (CPU only, nice 19, idle IO). The final script text is scanned
here with ssh_log.py's own DENY and RM rules before it is ever sent.
"""
import base64
import hashlib
import io
import json
import lzma
import sys
import tarfile
from pathlib import Path

T5 = Path(__file__).resolve().parents[5]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(T5 / 'cl131_post_seed2_tools/phase_b'))
import ssh_log  # noqa: E402  (only its DENY / RM / ALLOWED_RM rules are used)

ROOT_241 = '/home/thsxw/mtr_formal_241/throughput06_20261206'
PYTHON = '/home/thsxw/cl870_mtr_5090_short/venv/bin/python'
CACHE = '/mnt/evo/thsxw/womd_eval/formal_v1/cache'
H5_DIR = '/home/thsxw/cl722_supp06_20261129/eval_history_map'
TARGET = 960000  # formal actions in the prefix: 2,000 inputs/s upper planning rate x 480 s formal segment
MARGIN = 50 * 1024 ** 3

WORK = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
FILES = ([('cl131_post_seed2_tools/tools/cl131/' + p.name, p) for p in sorted((T5 / 'cl131_post_seed2_tools/tools/cl131').glob('*.py'))]
         + [(WORK + '/' + n, T5 / WORK / n) for n in ('entry.py', 'editor.py', 'mtr_adapter.py')]
         + [('cl722_mtr_trial_dispatch/' + n, T5 / 'cl722_mtr_trial_dispatch' / n) for n in ('trial_eval.py', 'trial_stats.py')]
         + [('derived/' + n, HERE / 'derived' / n) for n in ('build_womd_inputs.py', 'womd_throughput.py', 'verify_throughput.py')])

TEMPLATE = r'''set -u
# CL829 WOMD label-free throughput prep, step 1: deploy the code mirror and build the fixed inputs (CPU only).
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory --format=csv,noheader,nounits
date -Iseconds
R=__ROOT__
FREE=$(df -B1 --output=avail /home/thsxw/mtr_formal_241 | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES=$FREE MARGIN=__MARGIN__"
df -h /home/thsxw/mtr_formal_241 /mnt/evo
if [ "$FREE" -lt __MARGIN__ ]; then echo "STOP: /home free space below the 50 GiB margin"; exit 0; fi
if [ -e "$R" ]; then echo "STOP: $R already exists"; exit 0; fi
mkdir -m 700 "$R" && mkdir "$R/code" "$R/logs" && cd "$R" || { echo "STOP: cannot create $R"; exit 0; }
base64 -d > code.tar.xz <<'CL829_WOMD_B64'
__B64__
CL829_WOMD_B64
GOT=$(sha256sum code.tar.xz | cut -d' ' -f1)
echo "TAR_SHA256 $GOT"
if [ "$GOT" != "__TARSHA__" ]; then echo "STOP: tar SHA differs"; exit 0; fi
tar -xJf code.tar.xz -C code || { echo "STOP: untar failed"; exit 0; }
cd code
if sha256sum -c --quiet <<'CL829_WOMD_SUMS'
__SUMS__CL829_WOMD_SUMS
then echo "CODE_SUMS_OK"; else echo "STOP: code SHA list differs"; exit 0; fi
cd "$R"
cat > run_build_r1.sh <<'CL829_WOMD_RUN'
set -u
cd __ROOT__
echo "BUILD_START $(date -Iseconds) pid=$$"
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 __PYTHON__ -B code/derived/build_womd_inputs.py --cache __CACHE__ --h5-dir __H5DIR__ --out inputs_r1 --formal-action-target __TARGET__
echo "BUILD_EXIT $? $(date -Iseconds)"
CL829_WOMD_RUN
echo "RUN_BUILD_SHA256 $(sha256sum run_build_r1.sh | cut -d' ' -f1)"
nohup setsid bash run_build_r1.sh > logs/build_r1.log 2>&1 < /dev/null &
echo "BUILD_LAUNCHED pid=$!"
sleep 5
cat logs/build_r1.log
echo DEPLOY_END
'''


def main():
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=False)
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as tar:
        for arc, src in FILES:
            data = src.read_bytes()
            info = tarfile.TarInfo(arc)
            info.size, info.mtime, info.mode, info.uid, info.gid, info.uname, info.gname = len(data), 0, 0o600, 0, 0, '', ''
            tar.addfile(info, io.BytesIO(data))
    xz = lzma.compress(buf.getvalue(), format=lzma.FORMAT_XZ, preset=9)
    (out / 'code.tar.xz').write_bytes(xz)
    tar_sha = hashlib.sha256(xz).hexdigest()
    sums = ''.join('%s  %s\n' % (hashlib.sha256(src.read_bytes()).hexdigest(), arc) for arc, src in FILES)
    (out / 'CODE_SUMS.txt').write_bytes(sums.encode('utf-8'))
    b64 = base64.encodebytes(xz).decode('ascii').rstrip('\n')
    script = (TEMPLATE.replace('__B64__', b64).replace('__TARSHA__', tar_sha).replace('__SUMS__', sums)
              .replace('__ROOT__', ROOT_241).replace('__PYTHON__', PYTHON).replace('__CACHE__', CACHE)
              .replace('__H5DIR__', H5_DIR).replace('__TARGET__', str(TARGET)).replace('__MARGIN__', str(MARGIN)))
    deny = [m.group(0) for m in ssh_log.DENY.finditer(script)]
    rms = ssh_log.RM.findall(script)
    (out / 's1_deploy_build.sh').write_bytes(script.encode('utf-8'))
    report = {'files': len(FILES), 'tar_xz_sha256': tar_sha, 'tar_xz_bytes': len(xz), 'script_bytes': len(script.encode('utf-8')),
              'script_sha256': hashlib.sha256(script.encode('utf-8')).hexdigest(), 'ssh_log_deny_hits': deny, 'ssh_log_rm_hits': rms,
              'sums': sums.splitlines()}
    (out / 'MAKE_DEPLOY.json').write_text(json.dumps(report, indent=1) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k != 'sums'}, indent=1))


if __name__ == '__main__':
    main()
