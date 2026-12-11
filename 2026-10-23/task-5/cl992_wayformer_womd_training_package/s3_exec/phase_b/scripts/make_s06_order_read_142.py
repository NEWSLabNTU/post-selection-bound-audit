# CL992-S3 phase B: build the read-only 142 run of s06_window_order_r4.py (executor's own tooling, after the plan r4
# row F5 stop).  The check travels base64-encoded and runs from memory under venv310 (-I -B, nice 19); nothing is
# written on 142.  It lists names and modification times under the seed-06 data_production folder only.
# usage: python -I -B make_s06_order_read_142.py CHECK_PY OUT_SCRIPT
import base64, hashlib, sys
from pathlib import Path

S06_DATA = '/tmp3/thsxw_wf/cl807/production_s20261006_r1/data_production'


def main(src, out):
    b = Path(src).read_bytes()
    print('EMBED s06_window_order_r4 %s %s' % (hashlib.sha256(b).hexdigest(), src))
    b64 = base64.b64encode(b).decode('ascii')
    run = ("import base64, hashlib, sys; b = base64.b64decode(open('/dev/stdin').read()); "
           "print('LOADED s06_window_order_r4', hashlib.sha256(b).hexdigest(), flush=True); "
           "sys.argv = ['s06_window_order_r4.py'] + sys.argv[1:]; g = {'__name__': '__main__'}; "
           "exec(compile(b, '<s3:s06_window_order_r4.py>', 'exec'), g)")
    lines = ['set -u', 'export LC_ALL=C CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1', "date '+%F %T %z'", 'cd /',
             'PY=/home/thsxw/cl464/venv310/bin/python',
             "nice -n 19 $PY -I -B -c \"%s\" %s <<'B64EOF'" % (run, S06_DATA)]
    lines += [b64[i:i + 76] for i in range(0, len(b64), 76)] + ['B64EOF', 'echo "rc=$?"', "date '+%F %T %z'"]
    with open(out, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    print('SCRIPT %s sha256=%s' % (out, hashlib.sha256(Path(out).read_bytes()).hexdigest()))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
