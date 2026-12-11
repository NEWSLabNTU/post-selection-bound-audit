"""CL436 supplement 10: fix the test scripts' digests and make the remote deploy script. Validates everything first, then
creates three new files; runs nothing and contacts nothing.

  s10/tests/TESTS.sha256        the fixed digests, under the remote names
  s10/remote/r04_deploy.sh      the test scripts and lists as plain text, so that the ssh wrapper's guard reads them;
                                dev32.tar as gzip + hex, as data
  s10/records/T00_TEST_SCRIPTS.txt  local file, remote name, digest; and the guard's patterns applied to the tar's members,
                                which the guard cannot read in hex (listing only)
"""
import ast
import gzip
import hashlib
import pathlib
import re
import sys
import tarfile

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
DEV32 = '9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b'
CORE_TEST = '74cd5ee88a731fd9cc0ac480b7be99a894d515e13f213d56ea7f79a824631106'
SRC = {'tlib.py': S / 'tests/tlib.py', 't_ref.py': S / 'tests/t_ref.py', 't_expect.py': S / 'tests/t_expect.py',
       't_make.py': S / 'tests/t_make.py', 't_boundary.py': S / 'tests/t_boundary.py',
       't_check.py': S / 'tests/t_check_r2.py', 'master.sh': S / 'remote/master.sh',
       'test_cl485_core.py': T5 / 'cl488_projection_sign_core/test_cl485_core.py',
       'dev29.tar.sha256': R / 'exec/stage/dev29.tar.sha256', 'dev32.tar.sha256': S / 'stage/dev32.tar.sha256'}
OUT = [S / 'tests/TESTS.sha256', S / 'remote/r04_deploy.sh', S / 'records/T00_TEST_SCRIPTS.txt']
MARK = 'CL436_S10_PAYLOAD_7F3A'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not any(p.exists() for p in OUT), 'an output exists')
data = {k: p.read_bytes() for k, p in SRC.items()}
need(sha(data['test_cl485_core.py']) == CORE_TEST, 'core test digest')
for name, b in data.items():
    need(b.endswith(b'\n'), 'no final newline: ' + name)
    need(MARK not in b.decode('utf-8'), 'payload mark inside ' + name)
    if name.endswith('.py'):
        ast.parse(b.decode('utf-8'), name)
tar = (S / 'stage/dev32.tar').read_bytes()
need(sha(tar) == DEV32, 'dev32.tar digest')
sums = ''.join('%s  %s\n' % (sha(data[k]), k) for k in sorted(data))
hexed = gzip.compress(tar, mtime=0).hex()

L = ['nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader',
     'set -u -C',
     'R=/home/thsxw/cl436_womd_reader; D=$R/dev_32; TS=$R/tests_32',
     'PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
     'for p in $D $TS $R/t32 $R/harness_32 $R/t32.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done',
     'mkdir $D && mkdir $TS || exit 3',
     "$PY -I -B -c 'import sys, gzip; sys.stdout.buffer.write(gzip.decompress(bytes.fromhex(sys.stdin.read())))' "
     "> $D/code.tar <<'%s'" % MARK]
L += [hexed[i:i + 160] for i in range(0, len(hexed), 160)]
L += [MARK,
      'echo "%s  $D/code.tar" | sha256sum -c - || { echo "STOP: tar digest"; exit 4; }' % DEV32,
      'tar -C $D -xmf $D/code.tar || { echo "STOP: tar"; exit 4; }']
body = '\n'.join(L) + '\n'
for name in sorted(data):
    body += "cat > $TS/%s <<'%s'\n%s%s\n" % (name, MARK, data[name].decode('utf-8'), MARK)
body += "cat > $TS/TESTS.sha256 <<'%s'\n%s%s\n" % (MARK, sums, MARK)
body += '(cd $TS && sha256sum -c TESTS.sha256) || { echo "STOP: test script digests"; exit 4; }\n'
body += 'echo "deployed $(date -Ins)"; ls $D | tr "\\n" " "; echo; ls $TS | tr "\\n" " "; echo\n'

wrapper = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text(encoding='utf-8')
deny = re.compile(re.search(r'DENY = re\.compile\(r"(.+)"\)', wrapper).group(1))
rm = re.compile(re.search(r'RM = re\.compile\(r"(.+)"\)', wrapper).group(1))
listing = []
with tarfile.open(str(S / 'stage/dev32.tar')) as t:
    n = 0
    for m in t.getmembers():
        if m.isfile():
            n += 1
            text = t.extractfile(m).read().decode('utf-8', 'replace')
            for rx in (deny, rm):
                for hit in rx.finditer(text):
                    listing.append('%s:%d %r' % (m.name, text.count('\n', 0, hit.start()) + 1, hit.group(0)[:100]))
plain = [m.group(0) for rx in (deny, rm) for m in rx.finditer(body)]

record = ['local file | remote name | sha256']
record += ['%s | %s | %s' % (SRC[k].relative_to(T5).as_posix(), k, sha(data[k])) for k in sorted(data)]
record += ['TESTS.sha256 | %s' % sha(sums.encode('utf-8')), 'r04_deploy.sh | %s' % sha(body.encode('utf-8')),
           'dev32.tar as data: members listed %d, matches of the guard patterns %d' % (n, len(listing))] + listing
record += ['deploy script as sent: matches of the guard patterns %d %r' % (len(plain), plain)]
for p, text in zip(OUT, (sums, body, '\n'.join(record) + '\n')):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
print('\n'.join(record))
