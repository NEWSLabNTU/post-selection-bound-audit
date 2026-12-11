"""CL308 resume 3: print the smoke summary, or write work/gates/GUARD_CHANGE_RECORD.json (exclusive create).
usage: write_guard_record.py summary|write   (host side, standard library only)"""
import datetime
import hashlib
import json
import os
import sys

T = '/home/thsxw/cl131/cl308_womd_noise_w1'
N = T + '/ctl/w1r3_notes'


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


sm = json.load(open(T + '/work/smoke/SMOKE_RESULT.json'))
if sys.argv[1] == 'summary':
    print('passed', sm['passed'], 'torch', sm.get('torch'), 'cuda', sm.get('cuda'), 'python', sm['python'])
    print('guard', json.dumps(sm['guard'], sort_keys=True)[:2000])
    print('load_adapter', json.dumps(sm.get('load_adapter'), default=str)[:800])
    for k, r in sm['paths'].items():
        print(k, r['outcome'], r['seconds'], json.dumps(r.get('forward'))[:1200], r.get('exception'))
        if r.get('traceback'):
            print(r['traceback'][-1500:])
    if sm.get('setup_exception'):
        print('setup', sm['setup_exception'], sm['setup_traceback'][-1500:])
    sys.exit(0)

rec = {'record': 'CL308 guard change (dispatch PROMPT_CL308_WAVE1_RESUME3 '
                 '13ae51e77e9b9ce30729a52fd89bc2092631e563d5e91cec48497d26087873cf)',
       'written': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
       'file': 'cl308_common.py', 'old_sha256': h(N + '/cl308_common_s03.py'), 'new_sha256': h(T + '/code/cl308_common.py'),
       'diff_sha256': h(N + '/cl308_common.diff'), 'diff': open(N + '/cl308_common.diff', encoding='utf-8').read(),
       'function_digests': json.load(open(N + '/FUNC_DIGESTS.json')),
       'manifest_old_sha256': h(T + '/ctl/manifest_s03.sha256'), 'manifest_new_sha256': h(T + '/ctl/manifest_w1r3.sha256'),
       'guard_check': sm['guard'],
       'smoke': {'paths': sm['paths'], 'load_adapter': sm.get('load_adapter'), 'passed': sm['passed']},
       'smoke_result_sha256': h(T + '/work/smoke/SMOKE_RESULT.json'),
       'smoke_script_sha256': h(T + '/work/smoke/cl308_smoke.py'),
       'torch': sm.get('torch'), 'cuda': sm.get('cuda'), 'python': sm['python'],
       'reused_receipts': {n: h(T + '/work/gates/GATE_%s.json' % n) for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')},
       'reuse_basis': 'dispatch section 3 (user-approved): the six receipts recorded under the old cl308_common.py digest '
                      'are reused; their logs contain no "is blocked"; only install_guards changed'}
p = T + '/work/gates/GUARD_CHANGE_RECORD.json'
fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
os.write(fd, (json.dumps(rec, indent=1, sort_keys=True, default=str) + '\n').encode('utf-8'))
os.fsync(fd)
os.close(fd)
print('GUARD_CHANGE_RECORD', h(p))
