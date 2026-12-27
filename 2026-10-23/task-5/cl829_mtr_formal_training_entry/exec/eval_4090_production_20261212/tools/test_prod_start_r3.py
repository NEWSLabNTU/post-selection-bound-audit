"""r3: tests make_prod_start_r2.py.  r2: bytes instead of write_text(newline=), which Python 3.9 lacks; supersedes test_prod_start.py.  Tests of make_prod_start.py and chain_prod.sh with stand-ins; starts nothing on a server.
usage: python -B tools/test_prod_start.py WORK_DIR BASH_EXE      (WORK_DIR new; BASH_EXE = Git Bash by full path)"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger_4090_r2 as L  # noqa: E402
import make_prod_start_r2 as M  # noqa: E402

W, BASH = Path(sys.argv[1]), sys.argv[2]
W.mkdir(parents=True)
SET = 'prod_s06_gpu1'
ok = []


def check(name, good, note=''):
    ok.append(bool(good))
    print('PASS' if good else 'FAIL', name, note)


cores = [x.split()[1] for x in (M.H / 'jobs' / SET / 'ORDER.txt').read_text().splitlines()]


def release(name, text, result='RESULT: PASS\n', digest=None):
    d = W / (name + '.md')
    d.write_bytes(text.encode('utf-8'))
    s = hashlib.sha256(d.read_bytes()).hexdigest()
    r = W / (name + '_receipt.txt')
    r.write_text('file digest %s\n%s' % (digest or s, result), encoding='utf-8')
    return str(d), s, str(r)


def refused(args):
    try:
        M.build(SET, *args)
        return ''
    except SystemExit as e:
        return str(e)


good = release('good', 'release\n' + '\n'.join(cores) + '\n')
script = M.build(SET, *good)
check('a release naming both jobs gives a script', script.count(b'sha256sum -c') == 7 and b'test -z "$APPS"' in script)
check('missing certificate job refused', 'does not name prod_certificate_s06' in refused(release('one', 'release\n' + cores[0] + '\n')))
check('failed receipt refused', 'gate receipt' in refused(release('fail', '\n'.join(cores), 'RESULT: FAIL\n')))
check('receipt of another file refused', 'gate receipt' in refused(release('other', '\n'.join(cores), digest='0' * 64)))
check('wrong release digest refused', 'release digest' in refused((good[0], '1' * 64, good[2])))

# the written files are the intended bytes, and the release opens exactly the job it names
root = W / 'root'
(root / 'tools').mkdir(parents=True)
posix = lambda p: subprocess.run([BASH, '-c', 'cygpath -u "$1"', 'x', str(p)], capture_output=True, text=True).stdout.strip()
body = script.decode().split('cd $P\n', 1)[1].split('setsid nohup', 1)[0]
body = body.replace('sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK\n', '').replace('df -BG --output=avail /home/thsxw/labdrive_home $P\n', '')
head = 'set -eu\nP=%s\nmkdir -p $P/jobs\ncd $P\n' % posix(root)
(W / 'unpack.sh').write_bytes((head + body + 'echo UNPACKED\n').encode())
p = subprocess.run([BASH, posix(W / 'unpack.sh')], capture_output=True, text=True)
check('every carried file lands with its digest', p.returncode == 0 and p.stdout.count(': OK') == 6 and 'UNPACKED' in p.stdout, p.stderr[-200:])
p = subprocess.run([BASH, posix(W / 'unpack.sh')], capture_output=True, text=True)
check('a second run of the script stops', p.returncode != 0)
for line in (root / 'jobs' / SET / 'ORDER.txt').read_text().splitlines():
    job, digest, core = line.split()
    j = json.loads((root / 'jobs' / SET / (job + '.json')).read_bytes())
    rel = json.loads((root / 'release' / (job + '.json')).read_bytes())
    j2 = dict(j, release=str(root / 'release' / (job + '.json')))
    q = W / (job + '_local.json')
    q.write_bytes((json.dumps(j2, indent=1, sort_keys=True) + '\n').encode())
    check('the ledger program accepts the release of ' + job, L.load_job(q, hashlib.sha256(q.read_bytes()).hexdigest())['name'] == job and rel['job_core_sha256'] == core and j['selection'] == 'all')
    j3 = dict(j2, workers=j2['workers'] + 1)
    q.write_bytes((json.dumps(j3, indent=1, sort_keys=True) + '\n').encode())
    try:
        L.load_job(q, hashlib.sha256(q.read_bytes()).hexdigest())
        check('a changed job is refused', False)
    except SystemExit as e:
        check('a changed job is refused', 'no release' in str(e))

# the chain with a stub program: exit codes are taken from a list, one per call
chain = (HERE / 'chain_prod.sh').read_text()
for name, codes, want, calls in (('both_complete', [0, 0], 'CHAIN_COMPLETE', 2), ('worker_failed_then_continued', [3, 3, 0, 0], 'CHAIN_COMPLETE', 4), ('worker_failed_three_times', [3, 3, 3, 0], 'CHAIN_STOPPED', 3),
                                 ('refused', [2, 0], 'CHAIN_STOPPED', 1), ('busy_then_free', [4, 4, 0, 0], 'CHAIN_COMPLETE', 4), ('certificate_refused', [0, 2], 'CHAIN_STOPPED', 2)):
    d = W / name
    (d / 'log' / SET).mkdir(parents=True)
    (d / 'jobs' / SET).mkdir(parents=True)
    (d / 'jobs' / SET / 'ORDER.txt').write_bytes((M.H / 'jobs' / SET / 'ORDER.txt').read_bytes())
    (d / 'codes').write_bytes(('\n'.join(map(str, codes)) + '\n').encode())
    (d / 'stub.sh').write_bytes(b'#!/bin/bash\nN=$(cat $STUB_D/count 2>/dev/null || echo 0)\nN=$((N+1))\necho $N > $STUB_D/count\necho "$*" >> $STUB_D/calls\nexit $(sed -n "${N}p" $STUB_D/codes)\n')
    text = chain.replace('P=/home/thsxw/mtr_eval_118_20261212/prod_r1', 'P=%s\nexport STUB_D=$P' % posix(d)).replace('PY=/home/thsxw/cl820/cl823/venv/bin/python', 'PY="bash $P/stub.sh"').replace('PAUSE=120', 'PAUSE=0').replace('sleep 10;', 'sleep 0;')
    (d / 'chain.sh').write_bytes(text.encode())
    p = subprocess.run([BASH, posix(d / 'chain.sh'), SET, 'GPU-x'], capture_output=True, text=True)
    lines = (d / 'calls').read_text().splitlines()
    check('chain ' + name, want in p.stdout and len(lines) == calls and all('--job-sha256' in x for x in lines), '%d calls, rc %d' % (len(lines), p.returncode))
print('SUMMARY %d/%d' % (sum(ok), len(ok)))
sys.exit(0 if all(ok) else 1)
