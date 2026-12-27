"""Read named source members in memory only. No extraction to disk, no shell or target invocation."""
import hashlib,tarfile
from pathlib import Path
s=Path(__file__).resolve().parents[1]
w=s.parents[1]
pkg=w/'deploy_womd_v4.tar'
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(k,x,y):
    print(k,'| expected',y,'| observed',x,'|','MATCH' if x==y else 'MISMATCH',flush=True)
    if x!=y:
        raise SystemExit(1)
print('tool',sha(Path(__file__).read_bytes()))
v4={a[1]:a[0] for a in (line.split() for line in (s/'fetched/V4_SHA256.txt').read_text().splitlines())}
check('deploy',sha(pkg.read_bytes()),v4['deploy.tar'])
with tarfile.open(pkg,'r:') as t:
    for name in ('env.sh','wmo_label.py','wmo_gate.py','wmo_common.py'):
        member=next((a for a in t.getmembers() if a.name in (name,'./'+name)),None)
        if member is None or not member.isfile():
            print('unresolved',name)
            continue
        data=t.extractfile(member).read()
        check(name,sha(data),v4[name])
        if name=='env.sh':
            for i,line in enumerate(data.decode().splitlines(),1):
                print(i,line)
        else:
            check('local '+name,sha((w/'code'/name).read_bytes()),sha(data))
def lines(path):
    return path.read_text(encoding='utf-8').splitlines()
r3=s/'stage'
r2=s.parent/'s01/stage_r2'
call=lines(r3/'call_formal.sh')
check('command through shared line, with setsid and redirections accounted for',
      ('\n'.join(call[18:23])).split(' < /dev/null')[0].removeprefix('setsid '),
      ('\n'.join(lines(r2/'call_formal.sh')[18:23])).split(' > "$EV/stdout.log"')[0])
for name,first,last in [('call_formal.sh',5,8),('shared_log.py',21,23)]:
    a=lines(r3/name)
    b=lines(r3/('call_rehearsal.sh' if name=='call_formal.sh' else 'shared_log_rehearsal.py'))
    check('delta '+name,[i for i in range(1,max(len(a),len(b))+1) if a[i-1:i]!=b[i-1:i]],list(range(first,last+1)))
common=lines(r3/'wmo_start_common.sh')
check('common pinned',sha((r3/'wmo_start_common.sh').read_bytes()),call[10].split(' = ')[1].split()[0])
check('evidence pinned',sha((r3/'wmo_evidence.py').read_bytes()),common[7].split('=')[1])
check('config',call[6].split('=')[1],v4['../cfg_v4/config_real.json'])
check('gate function',common[46:61],lines(r2/'wmo_start_common.sh')[46:61])
print('RESULT: PASS')
