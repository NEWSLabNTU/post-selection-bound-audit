"""CL123 W8: writes the scripts for 139 sent through sandbox_tool/sandbox_ssh.py --script.
  python -B tools/make_w8_scripts_139.py stat | bench | speed
-> scripts_139/w8_<name>.sh, exclusively; prints its SHA-256.  Every script: nvidia-smi first; df -B1 /mnt/wd and the 150,000,000,000 B floor
before any write; writes only under /mnt/wd/thsxw/cl123_sbx; every interpreter call reads /dev/null; data files are only read
(and evicted from the page cache with posix_fadvise DONTNEED through a read-only descriptor); ends with '=== end'."""
import base64
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
SBX = '/mnt/wd/thsxw/cl123_sbx'
T139 = '/mnt/wd/thsxw/unitraj_av2_v1'
PY = T139 + '/env/miniforge3/envs/unitraj_cu128/bin/python'
SRC = T139 + '/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
H5DIR = T139 + '/data/h5_trainorder'
H = H5DIR + '/train-s02-batch-0001-autobot-full/0.h5'
SEED2 = SBX + '/diag/order_01/s4_order/sample_manifest.jsonl'
SEED1 = SBX + '/runtime/s1/cl123-s1-139-s20261006-o20261006/runs/566cd9dde31f45b59d438d554daa9813/sample_manifest.jsonl'
EXPECTED = os.path.join(os.path.dirname(TASK), 'cl118_transfer_243_to_139', 'tool', 'expected_h5.sha256')
sys.path.insert(0, os.path.join(TASK, 'sandbox_tool'))
import sandbox_ssh  # noqa: E402

HEAD = '''#!/usr/bin/env bash
# CL123 W8 on 139: {what}
set -u
export LC_ALL=C
SBX={sbx}
PY={py}
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.used,utilization.gpu --format=csv 2>&1; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
echo "=== host"; hostname; date -Is; uptime
echo "=== df"; df -B1 /mnt/wd
AVAIL=$(df -B1 --output=avail /mnt/wd | tail -1 | tr -d ' ')
echo "avail=$AVAIL"
'''
LOW = 'if [ "$AVAIL" -lt 150000000000 ]; then echo "STOP: /mnt/wd available below 150,000,000,000 B, no new content"; echo "=== end"; exit 3; fi\n'
OTHERS = '''echo "--- pressure/io"; cat /proc/pressure/io; echo "--- loadavg"; cat /proc/loadavg
echo "--- diskstats sda sdb"; grep -E ' sd[ab] ' /proc/diskstats
echo "--- other users' processes (ps only, top 15 by cpu)"; ps -eo user,pid,pcpu,pmem,etime,stat,comm --sort=-pcpu | awk -v me="$(id -un)" 'NR==1 || $1 != me' | head -16
echo "--- D-state processes (any user)"; ps -eo user,pid,stat,comm | awk '$3 ~ /^D/' | head -20
'''
IDLE = '''used=$(nvidia-smi --id=0 --query-gpu=memory.used --format=csv,noheader,nounits 2>/dev/null | tr -d ' ')
uuid=$(nvidia-smi --id=0 --query-gpu=uuid --format=csv,noheader 2>/dev/null | tr -d ' ')
napps=$(nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader 2>/dev/null | tr -d ' ' | grep -c "^$uuid$")
echo "gpu0 used_mib=$used compute_apps=$napps"
GPU_IDLE=0; if [ -n "$used" ] && [ "$used" -lt 1000 ] && [ "$napps" -eq 0 ]; then GPU_IDLE=1; fi
'''
TAIL = 'echo "=== end"\n'


def embed(dest, data):
    return 'base64 -d > "%s" <<\'B64_EOF\'\n%sB64_EOF\n' % (dest, base64.encodebytes(data).decode('ascii'))


def stat_body():
    names = [line.split(None, 1)[1].strip() for line in open(EXPECTED, encoding='utf-8') if line.strip()]
    assert len(names) == 40
    out = 'echo "=== cl118 STATUS"; cat /mnt/wd/thsxw/cl118_transfer/STATUS\n'
    out += 'echo "=== cl118 processes of this account (job.sh / rsync / sha256sum)"; ps -o pid,etime,cmd -u "$(id -un)" | grep -E \'job\\.sh|rsync|sha256sum\' | grep -v grep || echo none\n'
    out += 'echo "=== verify.txt (full text)"; cat /mnt/wd/thsxw/cl118_transfer/verify.txt; echo "verify_ok_lines=$(grep -c \': OK$\' /mnt/wd/thsxw/cl118_transfer/verify.txt) verify_lines=$(wc -l < /mnt/wd/thsxw/cl118_transfer/verify.txt)"\n'
    out += 'echo "=== stat (size mtime name) of the 40 files of expected_h5.sha256"\ncd %s || exit 3\nstat -c \'%%s %%Y %%n\' %s\n' % (H5DIR, ' '.join(names))
    return out


def bench_body():
    data = open(os.path.join(HERE, 'bench_139.py'), 'rb').read()
    return '''B=$SBX/bench_01
if [ -e "$B" ]; then echo "STOP: $B exists"; echo "=== end"; exit 3; fi
if [ ! -f {seed2} ] || [ ! -f {seed1} ]; then echo "STOP: a manifest is missing"; echo "=== end"; exit 3; fi
SZ=$(stat -c %s {h} 2>/dev/null || echo missing); echo "h5_size=$SZ"
if [ "$SZ" != "10747758300" ]; then echo "STOP: 0.h5 size is not 10747758300"; echo "=== end"; exit 3; fi
echo "cl118_status=$(cat /mnt/wd/thsxw/cl118_transfer/STATUS 2>&1)"
mkdir "$B" || {{ echo "STOP: mkdir"; echo "=== end"; exit 3; }}
{embed}sha256sum "$B/bench_139.py"
echo "=== before"
{others}echo "=== fincore before"; fincore {h} 2>&1
echo "=== run (N=4096 per mode)"
timeout 3000 "$PY" -I "$B/bench_139.py" {h} 4096 {seed2} {seed1} < /dev/null > "$B/bench.out" 2> "$B/bench.err"; echo "bench_rc=$?"
cat "$B/bench.out"; echo "--- stderr (first 40 lines)"; head -40 "$B/bench.err"
echo "=== fincore after"; fincore {h} 2>&1
echo "=== after"
{others}du -sb "$B"
'''.format(seed2=SEED2, seed1=SEED1, h=H, embed=embed('$B/bench_139.py', data), others=OTHERS)


def speed_body(attempt='01'):
    data = open(os.path.join(HERE, 'speed_139.py'), 'rb').read()
    out = '''S=$SBX/speed_''' + attempt + '''
if [ -e "$S" ]; then echo "STOP: $S exists"; echo "=== end"; exit 3; fi
if [ ! -f {seed2} ] || [ ! -f {seed1} ]; then echo "STOP: a manifest is missing"; echo "=== end"; exit 3; fi
mkdir "$S" || {{ echo "STOP: mkdir"; echo "=== end"; exit 3; }}
{embed}sha256sum "$S/speed_139.py"
cd "$S" || exit 3
'''.format(seed2=SEED2, seed1=SEED1, embed=embed('$S/speed_139.py', data))
    for k, order in enumerate(('file', 'seed2', 'seed2', 'file'), 1):
        out += '''echo "=== run {k}: order {order} (ABBA)"
{others}{idle}if [ "$GPU_IDLE" != 1 ]; then echo "SKIP run {k}: GPU0 not idle"; else
  echo "--- fincore before"; fincore {h} 2>&1
  CUDA_DEVICE_ORDER=PCI_BUS_ID CUDA_VISIBLE_DEVICES=0 PYTHONHASHSEED=20261006 CUBLAS_WORKSPACE_CONFIG=:4096:8 \\
    PYTHONPATH="{t}/repos/MetaDrive:{t}/repos/ScenarioNet" timeout 1500 "$PY" -B -s "$S/speed_139.py" "{src}" "{t}" 124 {order} {seed2} {seed1} \\
    < /dev/null > "$S/run{k}_{order}.out" 2> "$S/run{k}_{order}.err"
  echo "speed_rc=$?"
  grep '^RESULT_JSON' "$S/run{k}_{order}.out"; echo "--- stderr tail"; tail -8 "$S/run{k}_{order}.err"
fi
'''.format(k=k, order=order, others=OTHERS, idle=IDLE, h=H, t=T139, src=SRC, seed2=SEED2, seed1=SEED1)
    out += 'echo "=== after"\n' + OTHERS + 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv 2>&1\nls -la "$S"; du -sb "$S"\n'
    return out


def main(name, attempt=None):
    head = HEAD.format(what=name, sbx=SBX, py=PY)
    fname = 'w8_%s.sh' % name
    if name == 'stat':
        text = head + stat_body() + TAIL
    elif name == 'bench':
        text = head + LOW + bench_body() + TAIL
    elif name == 'speed':
        text = head + LOW + speed_body(attempt or '01') + TAIL
        if attempt:  # a later attempt in a new directory: speed_01 was made when the card was busy and every run was skipped
            fname = 'w8_speed_%s.sh' % attempt
    elif name == 'gpucheck':
        text = '#!/usr/bin/env bash\n# CL123 W8: is GPU0 of 139 idle? read only\nset -u\nexport LC_ALL=C\n' + \
               'date -Is\nnvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader 2>&1\nnvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader 2>&1\ncat /proc/loadavg\n' + TAIL
    else:
        raise SystemExit('unknown %s' % name)
    if sandbox_ssh.DENY_ALL.search(text):
        raise SystemExit('%s trips the wrapper deny pattern' % fname)
    data = text.encode('utf-8')
    with open(os.path.join(TASK, 'scripts_139', fname), 'xb') as handle:
        handle.write(data)
    print('%s %s %d' % (hashlib.sha256(data).hexdigest(), fname, len(data)))


if __name__ == '__main__':
    main(*sys.argv[1:3])
