# CL992-S3 phase B r3: build the read-only 142 run of s3_throttle_r3.py (plan r3 first runs).  The module travels
# base64-encoded and runs from memory under the interpreter the controller uses (venv310, -I -B), so nothing is written
# on 142.  Runs: `gate` (the /proc scan for CL807 CPU-gate shards) and `mtr-clean-hour` on the bound MTR timing file
# (inode 83100216) with no busy interval, which prints wall_minus_mono, the last end_s and the host's monotonic time,
# so the reading shows whether end_s follows the monotonic clock; between them the unchanged `mtr` reader (PID 632320,
# run_end_record.json) says whether MTR is still active.  Prints the module's SHA-256 from the bytes executed.
# usage: python -I -B make_r3_check_142.py THROTTLE_R3 OUT_SCRIPT
import base64, hashlib, sys
from pathlib import Path

RUN = '/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9'
TIMING, END_RECORD = RUN + '/timing_rank0.jsonl', RUN + '/run_end_record.json'


def main(src, out):
    b = Path(src).read_bytes()
    print('EMBED s3_throttle_r3 %s %s' % (hashlib.sha256(b).hexdigest(), src))
    b64 = base64.b64encode(b).decode('ascii')
    run = ("import base64, hashlib, sys; b = base64.b64decode(open('/dev/stdin').read()); "
           "print('LOADED s3_throttle_r3', hashlib.sha256(b).hexdigest(), flush=True); "
           "sys.argv = ['s3_throttle_r3.py'] + sys.argv[1:]; g = {'__name__': '__main__'}; "
           "exec(compile(b, '<s3:s3_throttle_r3.py>', 'exec'), g)")
    lines = ['nvidia-smi -L', 'set -u', 'export LC_ALL=C CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1', "date '+%F %T %z'", 'cd /',
             'PY=/home/thsxw/cl464/venv310/bin/python']
    for args in (['gate'], ['mtr', '--timing', TIMING, '--end-record', END_RECORD, '--pid', '632320', '--cmd-contains', 'MTR_NUPLAN_S20261006_NAS_A0002.json', '--expect-ino', '83100216', '--hours', '1'],
                 ['mtr-clean-hour', '--timing', TIMING, '--expect-ino', '83100216']):
        lines += ['echo "== %s"' % ' '.join(args[:1]),
                  "nice -n 19 $PY -I -B -c \"%s\" %s <<'B64EOF'" % (run, ' '.join(args))]
        lines += [b64[i:i + 76] for i in range(0, len(b64), 76)] + ['B64EOF', 'echo "rc=$?"']
    lines += ["date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('SCRIPT %s sha256=%s' % (out, hashlib.sha256(Path(out).read_bytes()).hexdigest()))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
