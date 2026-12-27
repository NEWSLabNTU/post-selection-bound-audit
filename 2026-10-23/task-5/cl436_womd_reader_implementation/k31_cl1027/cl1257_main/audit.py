"""Read this turn's explicit PC operations and the enumerated CL1257 SSH logs only."""
from pathlib import Path
import json,re,hashlib,sys
D=Path(__file__).resolve().parent
base=Path('cl131_post_seed2_tools/phase_b/ssh_log')
def sha(b):return hashlib.sha256(b).hexdigest()
rg=re.compile(r'(?i)(?<![\w./\\-])(?:scp|sftp|rm|rmdir|del|move-item|remove-item|kill|pkill|sudo|systemctl|shutdown|git\s+push|unlink|rmtree)(?![\w./\\-])')
calls=[]
for i,line in enumerate((D/'records/access.jsonl').read_text('utf8').splitlines(),1):
    v=json.loads(line)
    cmd=v.get('cmd','')
    t=re.search(r'--script ([^ ]+\.sh) --timeout ',cmd)
    if t:calls.append(Path(t[1]))
    print('PC',i,v['role'],v['id'],v.get('rc','write'),rg.findall(cmd))
jobs=sys.argv[1:]
print('SSH count expected',len(calls),'observed',len(jobs))
assert len(calls)==len(set(jobs))==len(jobs)
for script,j in zip(calls,jobs):
    path=base/(j+'_10.4.42.241')
    m=json.loads((path/'meta.json').read_bytes())
    req=(path/'request.txt').read_text('utf8')
    out=(path/'stdout.txt').read_bytes()
    err=(path/'stderr.txt').read_bytes()
    print('SSH',path,script.name,m['start'],m['end'],'rc expected 0 observed',m['rc'],
          'request stdout stderr lines from 1 to',len(req.splitlines()),len(out.splitlines()),len(err.splitlines()),
          'request expected',sha(script.read_bytes()),'observed',m['request_sha256'],'stdout',m['stdout_sha256'],'keywords',rg.findall(req))
    assert m['rc']==0 and sha(req.encode())==m['request_sha256']==sha(script.read_bytes())
    assert sha(out)==m['stdout_sha256'] and sha(err)==m['stderr_sha256']
print('Scope: Codex commandExecution/fileChange through evidence export, including all numbered SSH here. Later local audit, report and document checks outside snapshot. No OS-level trace.')
