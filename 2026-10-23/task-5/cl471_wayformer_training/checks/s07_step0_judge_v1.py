"""CL471 start, step 0: judge the saved step-0 outputs.  PROCEED only if every condition of report 06 section 4.2 and of ruling 9.1 holds.
usage: python checks/s07_step0_judge_v1.py VERIFY GATE_TABLE FINAL_STATE BACKEND   (record names under records/)"""
import datetime
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
verify, table, state, backend = [(H / 'records' / n).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n') for n in sys.argv[1:5]]
bad = []


def check(name, ok):
    print('OK  ' if ok else 'STOP', name)
    if not ok:
        bad.append(name)


check('six submitted SHAs', 'BYTES_AS_SUBMITTED' in verify and 'DIFF' not in verify and verify.count('OK  ') == 6)
check('eight approved SHAs', 'APPROVED_BYTES' in table and 'rows=8 differences=0' in table)
m = re.search(r'^AVAIL /home (\d+)$', state, re.M)
check('/home at or above 82 GB: %s' % (m and m.group(1)), bool(m) and int(m.group(1)) >= 82000000000)
check('state script rc 0', re.search(r'\[ssh_log\] #\d+ host=10\.2\.15\.142 rc=0', state) is not None)
check('no formal daemon', re.search(r'^formal_daemons 0$', state, re.M) is not None)
check('no training or launcher', re.search(r'^train_or_launch 0$', state, re.M) is not None)
for p in ('/tmp3/thsxw_wf/train', '/tmp3/thsxw_wf/formal_logs', '/home/thsxw/wf_train/tools/formal_daemon_v3_1.py'):
    check('absent ' + p, ('absent %s\n' % p) in state)
check('state file unchanged', 'state_sha d1e5a613afe3a6af65b2753d17dfeffebb80b300762db8600cdae3af87ee4e8a' in state)
check('acceptance 0001 unchanged', 'acceptance_sha 6afccd1c62bb0be031c5b5b73ce5f009eb35412d64a87624fb07e27e7070514c' in state)
check('backend script rc 0', re.search(r'\[ssh_log\] #\d+ host=10\.2\.15\.142 rc=0', backend) is not None and 'END_BACKEND' in backend)
check('gate config is the pinned one', '489c0f5bd520617c5941ddc8705e2e766bd5872ca5e2813705462249ec2b638c' in backend)
check('entry is the pinned one', '84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955' in backend)
check('generator is the pinned one', '85eae8a7abc2e4210b0cd7109a498c28376a4dde4dd0c5aa369ccd12b8f177fe' in backend)
check('budget code is the pinned one', '98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219' in backend)
check('backend is local', 'BACKEND class=LocalBudgetBackend ledger_endpoint=None' in backend)
check('the gate run settled locally', '"state": "LOCAL_SETTLED"' in backend)
print('JUDGED_AT', datetime.datetime.now().astimezone().isoformat(timespec='seconds'))
print('PROCEED' if not bad else 'DO_NOT_SEND %s' % bad)
sys.exit(3 if bad else 0)
