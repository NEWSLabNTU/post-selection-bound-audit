# CL992-S3 phase B r4: build the read-only 142 run of s3_throttle_r4.py (plan r4 rows F5 and F1/F2, first real run).
# The module travels base64-encoded and runs from memory under venv310 (-I -B), so nothing is written on 142.  Runs:
#   gate                the /proc scan for CL807 CPU-gate shards (state at the time of the read);
#   cl807               the r4 production reader on /tmp3/thsxw_wf/cl807 with no baseline dir (F1/F2 state of any
#                       seed-07/08 production root; names and modification times only);
#   cl807-s06           seed-06 pace per kind, now with the pooled windows per hour over non-resumed shares;
#   cl807-s06-spacing   seed-06 commit spacing for the min_commits rule of plan r4 row F5.
# Seed-06 inputs: the resume attempt's stdout (CL807_SHARE lines: which shares were resumed) and the seed-06
# data_production folder (window-pair names and modification times; no window file is opened).  The script also says
# whether that stdout file exists, because a missing file would leave resumed shares in the spacing sample.
# usage: python -I -B make_r4_s06_read_142.py THROTTLE_R4 OUT_SCRIPT
import base64, hashlib, sys
from pathlib import Path

CL = '/tmp3/thsxw_wf/cl807'
S06_STDOUT = CL + '/s06_resume_memory_v5/attempt01/stdout.txt'
S06_DATA = CL + '/production_s20261006_r1/data_production'


def main(src, out):
    b = Path(src).read_bytes()
    print('EMBED s3_throttle_r4 %s %s' % (hashlib.sha256(b).hexdigest(), src))
    b64 = base64.b64encode(b).decode('ascii')
    run = ("import base64, hashlib, sys; b = base64.b64decode(open('/dev/stdin').read()); "
           "print('LOADED s3_throttle_r4', hashlib.sha256(b).hexdigest(), flush=True); "
           "sys.argv = ['s3_throttle_r4.py'] + sys.argv[1:]; g = {'__name__': '__main__'}; "
           "exec(compile(b, '<s3:s3_throttle_r4.py>', 'exec'), g)")
    lines = ['nvidia-smi -L', 'set -u', 'export LC_ALL=C CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1', "date '+%F %T %z'", 'cd /',
             'PY=/home/thsxw/cl464/venv310/bin/python',
             'test -f %s && echo "S06_STDOUT present $(stat -c %%s %s) bytes" || echo "S06_STDOUT absent"' % (S06_STDOUT, S06_STDOUT)]
    for args in (['gate'], ['cl807', '--base', CL, '--min-commits', '2'], ['cl807-s06', '--stdout', S06_STDOUT, '--data', S06_DATA],
                 ['cl807-s06-spacing', '--stdout', S06_STDOUT, '--data', S06_DATA]):
        lines += ['echo "== %s"' % args[0],
                  "nice -n 19 $PY -I -B -c \"%s\" %s <<'B64EOF'" % (run, ' '.join(args))]
        lines += [b64[i:i + 76] for i in range(0, len(b64), 76)] + ['B64EOF', 'echo "rc=$?"']
    lines += ["date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('SCRIPT %s sha256=%s' % (out, hashlib.sha256(Path(out).read_bytes()).hexdigest()))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
