"""Audit exported actions from this Codex turn and only this task's SSH logs."""
from pathlib import Path
import hashlib,json,sys,re
here=Path(__file__).resolve().parent
base=Path('cl131_post_seed2_tools/phase_b/ssh_log')
poll_sha=hashlib.sha256((here/'poll_landed.sh').read_bytes()).hexdigest()
def h(b):return hashlib.sha256(b).hexdigest()
rg=re.compile(r'(?i)(?<![\w./\\-])(?:scp|sftp|rm|rmdir|del|move-item|remove-item|kill|pkill|sudo|systemctl|shutdown|git\s+push|unlink|rmtree|deploy)(?![\w./\\-])')
hits=[]
for i,line in enumerate((here/'records/access.jsonl').read_text('utf8').splitlines(),1):
    entry=json.loads(line)
    found=rg.findall(entry.get('cmd',''))
    if found:hits.append((i,found))
    print('PC',i,entry['id'],entry['role'],entry.get('rc','fileChange'))
print('PC lexical matches',hits)
polls=[7586]
for log in sorted((here/'records').glob('poll_*.txt')):
    tx=log.read_text('utf8')
    polls.extend(map(int,re.findall(r'\[ssh_log\] #(\d+) host=10\.4\.42\.241',tx)))
tasks=polls+list(map(int,sys.argv[1:]))
assert len(tasks)==len(set(tasks))
for n in tasks:
    root=base/(str(n)+'_10.4.42.241')
    raw=json.loads((root/'meta.json').read_bytes())
    req=(root/'request.txt').read_text('utf8')
    out=(root/'stdout.txt').read_bytes()
    err=(root/'stderr.txt').read_bytes()
    assert raw['n']==n and raw['host']=='10.4.42.241'
    assert h(out)==raw['stdout_sha256'] and h(err)==raw['stderr_sha256']
    assert h(req.encode())==raw['request_sha256']
    if n in polls:
        assert raw['request_sha256']==poll_sha
        if n!=polls[-1] and raw['rc']==0:assert b'WAITING_FOR_LANDED' in out
    print('SSH',root,'poll' if n in polls else 'arrival',raw['start'],raw['end'],'rc',raw['rc'],
          'request 1..',len(req.splitlines()),'out 1..',len(out.splitlines()),'err 1..',len(err.splitlines()),
          raw['request_sha256'],raw['stdout_sha256'],'matches',rg.findall(req))
print('Covered commandExecution/fileChange to export point and numbered SSH requests. Audit and document finalization after snapshot, no OS syscall trace.')
