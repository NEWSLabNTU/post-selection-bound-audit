"""Local Linux synthetic check. Bytes delivered on stdin. No deployment."""
import subprocess
def trial(prefix):
    raw=b"""set -eu
umask 077
ulimit -c 0
/usr/bin/python3 -IB -c 'print(1)' >/dev/null 2>&1 || exit $?
"""+prefix+b"""/usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 /usr/bin/python3 -IB -X utf8 - <<'ONLY_SIMULATION'
import resource
print('prior_child_peak_nonzero' if resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss>0 else 'fresh_parent')
ONLY_SIMULATION
exit "$?"
"""
    q=subprocess.run(['wsl.exe','--distribution','Ubuntu-22.04','--cd','/','--exec','/bin/bash','--noprofile','--norc','-s'],input=raw,capture_output=True,timeout=45)
    if q.returncode or q.stderr:
        print('WSL helper rc',q.returncode,'stderr present',bool(q.stderr))
        if q.returncode:raise SystemExit(1)
    out=q.stdout.decode('ascii').strip()
    assert out in ('prior_child_peak_nonzero','fresh_parent')
    return out
for prefix,expected in [(b'exec ','prior_child_peak_nonzero'),(b'','fresh_parent')]:
    observed=trial(prefix)
    print('exec' if prefix else 'wait','observed',observed,'expected',expected)
    assert observed==expected
