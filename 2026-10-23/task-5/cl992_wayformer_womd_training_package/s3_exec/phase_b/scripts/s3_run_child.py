# CL992-S3 phase B: run one command as a child and write a receipt with its exit code, clock start and end, and the
# child's peak resident set (ru_maxrss of RUSAGE_CHILDREN, KiB on Linux; one child per call, so this is its VmHWM).
# usage: python -B s3_run_child.py RECEIPT -- CMD [ARGS...]      exit code = the child's
import json, resource, subprocess, sys, time
from datetime import datetime


def now():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    i = sys.argv.index('--')
    receipt, cmd = sys.argv[1], sys.argv[i + 1:]
    t0, m0 = now(), time.monotonic()
    rc = subprocess.call(cmd)
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    out = dict(cmd=cmd, exit_code=rc, started=t0, ended=now(), seconds=round(time.monotonic() - m0, 1),
               child_maxrss_kib=ru.ru_maxrss, child_utime_s=round(ru.ru_utime, 1), child_stime_s=round(ru.ru_stime, 1))
    with open(receipt, 'x') as f:
        json.dump(out, f, indent=2)
    print('S3_CHILD', json.dumps(out), flush=True)
    return rc


if __name__ == '__main__':
    sys.exit(main())
