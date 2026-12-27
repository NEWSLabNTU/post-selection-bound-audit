"""ACCEPTANCE_PLAN = PLAN_BODY.md + digests of the scripts; its own digest and the time go to records/PLAN_SHA256.txt."""
import datetime
import hashlib
s = lambda p: hashlib.sha256(open(p, 'rb').read().replace(b'\r\n', b'\n')).hexdigest()  # noqa: E731
names = ['code/' + n for n in ('preflight_b.py', 'launch_formal.sh', 'make_release.py', 'shared_log_start.py', 'shared_log_end.py')] + \
        ['check/' + n for n in ('check_release.py', 'check_launcher_text.py', 'test_shared_log.py', 'check_rehearsal.py', 'build_rehearsal.py')] + ['remote/chain_cl1135.sh', 'remote/c_deploy.sh']
t = open('check/PLAN_BODY.md', encoding='utf-8').read().replace('\r\n', '\n') + '\n```text\n' + ''.join('%s  %s\n' % (s(n), n) for n in names) + '```\n'
open('ACCEPTANCE_PLAN_CL1135.md', 'x', encoding='utf-8', newline='\n').write(t)
line = '%s %s ACCEPTANCE_PLAN_CL1135.md\n' % (datetime.datetime.now().astimezone().isoformat(timespec='seconds'), s('ACCEPTANCE_PLAN_CL1135.md'))
open('records/PLAN_SHA256.txt', 'x', newline='\n').write(line)
print(line)
