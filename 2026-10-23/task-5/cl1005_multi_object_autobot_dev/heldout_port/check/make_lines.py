"""Rehearsal start lines: for each case one temporary copy of the PC access log, the first half written there by ho_access_log.py.  The real log is only read.
usage: make_lines.py P3_OUTPUT READER SEAL REAL_LOG OUT_DIR > lines.sh      prints shell text that places RELEASE.start_line files"""
import hashlib, os, re, shutil, subprocess, sys
out3, reader, seal, real, d = sys.argv[1:]
here = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(newline='\n')
before = hashlib.sha256(open(real, 'rb').read()).hexdigest()
os.makedirs(d)
for k, rel, t in re.findall(r'^RELEASE (\w+) ([0-9a-f]{64}) (\S+)\s*$', open(out3, encoding='utf-8').read(), re.M):
    log = '%s/log_%s.md' % (d, k)
    shutil.copyfile(real, log)
    r = subprocess.run([sys.executable, '-B', here + '/../code/launch/ho_access_log.py', 'start', reader, log, t.replace('_', ' '), rel, seal, '%s/record_start_%s.json' % (d, k), '%s/line_%s.txt' % (d, k)],
                       capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    print(k, r.returncode, r.stdout.strip(), r.stderr.strip()[-300:], file=sys.stderr)
    assert r.returncode == 0
    b = open('%s/line_%s.txt' % (d, k), 'rb').read()
    import base64
    print("echo %s | base64 -d > $R/standin/rel/%s.md.start_line; L_%s=%s; REL_%s=%s" % (base64.b64encode(b).decode(), k, k, hashlib.sha256(b.rstrip(b'\n')).hexdigest(), k, rel))
assert hashlib.sha256(open(real, 'rb').read()).hexdigest() == before
