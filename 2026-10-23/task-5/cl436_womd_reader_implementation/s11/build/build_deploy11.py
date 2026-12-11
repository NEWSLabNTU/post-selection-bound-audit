"""CL436 supplement 11: fix the scripts' digests and make the deploy script. Validates first, then writes three new files;
runs nothing and contacts nothing.

Everything is sent as plain text, so that the ssh wrapper's guard reads it. t11_cohort.py is a package member
(standin/cohort.py, already on 241) plus a diff: the diff is sent, applied into a new file, and the result must have
the digest fixed here. The guard's patterns are also applied to that result, as listing (supplement 11 ruling M).
"""
import ast
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
SEND = {n: S / 'tests' / n for n in ('lib11.py', 'expect11.py', 'm_layout.py', 'm_cohort.py', 'm_timed.py', 'm_run.py',
                                    'm_release.py', 't_check11.py')}
SEND.update({'tlib.py': R / 's10/tests/tlib.py', 'dev32.tar.sha256': R / 's10/stage/dev32.tar.sha256',
             's1_prepare_check.py': S / 'preaccess/s1_prepare_check.py', 'master11.sh': S / 'remote/master11.sh',
             't11_cohort.diff': S / 'records/D01_t11_cohort_vs_dev32.diff'})
COHORT = S / 'tests/t11_cohort.py'
SRC = R / 's10/stage/dev32/standin/cohort.py'
OUT = [S / 'tests/TESTS.sha256', S / 'remote/r04_deploy.sh', S / 'records/T00_TEST_SCRIPTS.txt']
MARK = 'CL436_S11_PAYLOAD_5C2E'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


need(not any(p.exists() for p in OUT), 'an output exists')
data = {k: p.read_bytes() for k, p in SEND.items()}
cohort = COHORT.read_bytes()
for name, b in list(data.items()) + [('t11_cohort.py', cohort)]:
    need(b.endswith(b'\n'), 'no final newline: ' + name)
    need(b'\r' not in b, 'carriage return: ' + name)
    need(MARK not in b.decode('utf-8'), 'payload mark inside ' + name)
    if name.endswith('.py'):
        ast.parse(b.decode('utf-8'), name)
fixed = dict(data, **{'t11_cohort.py': cohort})
sums = ''.join('%s  %s\n' % (sha(fixed[k]), k) for k in sorted(fixed))

body = '\n'.join([
    'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader',
    'set -u -C',
    'R=/home/thsxw/cl436_womd_reader; D=$R/dev_32; TS=$R/tests_s11',
    'for p in $TS $R/t11 $R/t11.log; do test -e $p && { echo "STOP: exists $p"; exit 3; }; done',
    'command -v patch > /dev/null || { echo "STOP: no patch tool"; exit 3; }',
    'echo "%s  $D/standin/cohort.py" | sha256sum -c - || { echo "STOP: generator source"; exit 4; }' % sha(SRC.read_bytes()),
    'mkdir $TS || exit 3']) + '\n'
for name in sorted(data):
    body += "cat > $TS/%s <<'%s'\n%s%s\n" % (name, MARK, data[name].decode('utf-8'), MARK)
body += "cat > $TS/TESTS.sha256 <<'%s'\n%s%s\n" % (MARK, sums, MARK)
body += 'patch --quiet -o $TS/t11_cohort.py $D/standin/cohort.py < $TS/t11_cohort.diff || { echo "STOP: patch"; exit 4; }\n'
body += '(cd $TS && sha256sum -c TESTS.sha256) || { echo "STOP: script digests"; exit 4; }\n'
body += 'echo "deployed $(date -Ins)"; ls $TS | tr "\\n" " "; echo\n'

wrapper = (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py').read_text(encoding='utf-8')
pats = [re.compile(re.search(r'%s = re\.compile\(r"(.+)"\)' % n, wrapper).group(1)) for n in ('DENY', 'RM')]
plain = [m.group(0) for rx in pats for m in rx.finditer(body)]
need(not plain, 'guard patterns match the deploy script: %r' % plain[:5])
text = cohort.decode('utf-8')
derived = ['t11_cohort.py:%d %r' % (text.count('\n', 0, m.start()) + 1, m.group(0)[:100])
           for rx in pats for m in rx.finditer(text)]

record = ['local file | remote name | sha256']
record += ['%s | %s | %s' % (SEND[k].relative_to(T5).as_posix(), k, sha(data[k])) for k in sorted(data)]
record += ['%s | t11_cohort.py (made on 241 by patch from dev32 and the diff) | %s' % (COHORT.relative_to(T5).as_posix(),
                                                                                    sha(cohort))]
record += ['TESTS.sha256 | %s' % sha(sums.encode('utf-8')), 'r04_deploy.sh | %s' % sha(body.encode('utf-8')),
           'deploy script as sent: matches of the guard patterns 0',
           'derived generator, not sent as text: matches of the guard patterns %d' % len(derived)] + derived
for p, t in zip(OUT, (sums, body, '\n'.join(record) + '\n')):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(t)
print('\n'.join(record))
