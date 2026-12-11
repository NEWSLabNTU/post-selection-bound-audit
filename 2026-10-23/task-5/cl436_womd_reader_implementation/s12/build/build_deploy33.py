"""CL436 supplement 12: fix the test scripts' digests and make the deploy script. Validates first, then writes three new
files; runs nothing and contacts nothing.

  s12/tests/TESTS.sha256          the fixed digests, under the remote names
  s12/remote/r04_deploy.sh        dev33.tar as gzip + hex, as data (supplement 11 ruling M); every script as plain text,
                                  so that the ssh wrapper's guard reads it
  s12/records/T00_TEST_SCRIPTS.txt  local file, remote name, digest; the guard's patterns applied to the tar's members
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
DEV33 = '07f382a5455e6d9dfb0d0a4fa60fc4378c7d222369ccb7917a6163ecd0e78d7e'
PINNED = {                                               # reused without a change
    'tlib.py': ('s10/tests/tlib.py', 'e7628ed596008748381337737823150d4624b5d7fae5c80d78cd82ef7b35ad0b'),
    't_ref.py': ('s10/tests/t_ref.py', '44670e3d29af250f557dccf8d982c90217c12ac035ea1124537b303378444eec'),
    'lib11.py': ('s11/tests/lib11.py', '99cb7d220121b1738a9f00b4a3fc6057d95081135a56882f1cdcad74a8072bf9'),
    'expect11.py': ('s11/tests/expect11.py', 'b77780c47d67e4ade27143cc5cb4cddbd25717a193baa2c357ae069b79f5fefe'),
    'm_run.py': ('s11/tests/m_run.py', '48a470379021ffec3cf701c9d94b1b39bcb2b2badbbf51816c4c62ded3433e3d'),
    'm_timed.py': ('s11/tests/m_timed.py', '42a097e7da06a8262b70033aef67fbb2022b7cbe44008a0f6809a65d7f8c301c'),
    'm_release.py': ('s11/tests/m_release.py', '9c0ff7fcf72bac9be7c71309515bd131df79d20e7583b7dce017975ee985186f'),
}
SEND = {name: R / rel for name, (rel, _) in PINNED.items()}
for name in ('t33_ref.py', 't33_expect.py', 't33_make.py', 't33_check.py', 't33_boundary.py', 't33_check11.py',
             't33_delta.py', 't33_counted.py', 't33_t3.py', 't33_leaves.py', 't33_boundary_leaves.py', 'm_config33.py',
             'm_sizes.py'):
    SEND[name] = S / 'tests' / name
SEND.update({'master33.sh': S / 'remote/master33.sh',
             's1_prepare_check_r2.py': S / 'preaccess/s1_prepare_check_r2.py',
             'test_cl485_core.py': T5 / 'cl488_projection_sign_core/test_cl485_core.py',
             'dev29.tar.sha256': R / 'exec/stage/dev29.tar.sha256',
             'dev32.tar.sha256': R / 's10/stage/dev32.tar.sha256',
             'dev33.tar.sha256': S / 'stage/dev33.tar.sha256'})
CORE_TEST = '74cd5ee88a731fd9cc0ac480b7be99a894d515e13f213d56ea7f79a824631106'
OUT = [S / 'tests/TESTS.sha256', S / 'remote/r04_deploy.sh', S / 'records/T00_TEST_SCRIPTS.txt']
MARK = 'CL436_S12_PAYLOAD_9D41'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not any(p.exists() for p in OUT), 'an output exists')
data = {k: p.read_bytes() for k, p in SEND.items()}
for name, (_, want) in PINNED.items():
    need(sha(data[name]) == want, 'reused script differs: ' + name)
need(sha(data['test_cl485_core.py']) == CORE_TEST, 'core test digest')
for name, b in data.items():
    need(b.endswith(b'\n'), 'no final newline: ' + name)
    need(MARK not in b.decode('utf-8'), 'payload mark inside ' + name)
    if name.endswith('.py'):
        ast.parse(b.decode('utf-8'), name)
    if name.endswith('.sh'):
        need(b'\r' not in b, 'carriage return: ' + name)
tar = (S / 'stage/dev33.tar').read_bytes()
need(sha(tar) == DEV33, 'dev33.tar digest')
sums = ''.join('%s  %s\n' % (sha(data[k]), k) for k in sorted(data))
hexed = gzip.compress(tar, mtime=0).hex()

lines = ['nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader',
         'set -u -C',
         'R=/home/thsxw/cl436_womd_reader; D=$R/dev_33; TS=$R/tests_s12',
         'PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
         'for p in $D $TS $R/t33 $R/t33s $R/harness_33 $R/t33.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done',
         'mkdir $D && mkdir $TS || exit 3',
         "$PY -I -B -c 'import sys, gzip; sys.stdout.buffer.write(gzip.decompress(bytes.fromhex(sys.stdin.read())))' "
         "> $D/code.tar <<'%s'" % MARK]
lines += [hexed[i:i + 160] for i in range(0, len(hexed), 160)]
lines += [MARK,
          'echo "%s  $D/code.tar" | sha256sum -c - || { echo "STOP: tar digest"; exit 4; }' % DEV33,
          'tar -C $D -xmf $D/code.tar || { echo "STOP: tar"; exit 4; }']
body = '\n'.join(lines) + '\n'
for name in sorted(data):
    body += "cat > $TS/%s <<'%s'\n%s%s\n" % (name, MARK, data[name].decode('utf-8'), MARK)
body += "cat > $TS/TESTS.sha256 <<'%s'\n%s%s\n" % (MARK, sums, MARK)
body += '(cd $TS && sha256sum -c TESTS.sha256) || { echo "STOP: script digests"; exit 4; }\n'
body += 'echo "deployed $(date -Ins)"; ls $D | tr "\\n" " "; echo\n'

wrapper = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text(encoding='utf-8')
pats = [re.compile(re.search(r'%s = re\.compile\(r"(.+)"\)' % n, wrapper).group(1)) for n in ('DENY', 'RM')]
plain = [m.group(0) for rx in pats for m in rx.finditer(body)]
need(not plain, 'guard patterns match the deploy script as sent: %r' % plain[:5])
listing, n = [], 0
with tarfile.open(str(S / 'stage/dev33.tar')) as t:
    for m in t.getmembers():
        if m.isfile():
            n += 1
            text = t.extractfile(m).read().decode('utf-8', 'replace')
            for rx in pats:
                for hit in rx.finditer(text):
                    listing.append('%s:%d %r' % (m.name, text.count('\n', 0, hit.start()) + 1, hit.group(0)[:100]))

record = ['local file | remote name | sha256']
record += ['%s | %s | %s' % (SEND[k].relative_to(T5).as_posix(), k, sha(data[k])) for k in sorted(data)]
record += ['TESTS.sha256 | %s' % sha(sums.encode('utf-8')), 'r04_deploy.sh | %s' % sha(body.encode('utf-8')),
           'deploy script as sent: matches of the guard patterns 0',
           'dev33.tar as data: members listed %d, matches of the guard patterns %d' % (n, len(listing))] + listing
for p, text in zip(OUT, (sums, body, '\n'.join(record) + '\n')):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
print('\n'.join(record))
