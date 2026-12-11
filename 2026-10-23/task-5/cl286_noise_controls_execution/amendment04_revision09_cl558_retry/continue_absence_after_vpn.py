"""User restored VPN and explicitly authorized continuation after transport failure.

Use the identical saved remote query and target list. Recheck current local
absence, preserve the first SSH error, do not execute/retry P2 here.
"""
from pathlib import Path
import datetime,hashlib,json,subprocess
C=Path(__file__).resolve().parent;R=C/'records';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
plan=json.loads((R/'P2_CREATION_INVENTORY_PLAN.json').read_bytes());q=C/'remote_absence_inventory_bound.py'
old=json.loads((R/'absence_query.before.json').read_bytes())
assert sha(q)==old['scripts'][str(q)]
before={str(p):sha(p) for p in (Path(__file__),q)}
local=[dict(path=x['path'],exists=Path(x['path']).exists(),is_symlink=Path(x['path']).is_symlink()) for x in plan['local']]
patterns=[dict(parent=x['parent'],pattern=x['pattern'],matches=[str(p) for p in Path(x['parent']).glob(x['pattern'])]) for x in plan['patterns']]
save('absence_vpn.before.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scripts=before,local=local,patterns=patterns,authority='User: 我重连了VPN，刚才是超时了，请继续',first_stderr_sha256=sha(R/'absence_nvidia.stderr.txt')))
assert all(not x['exists'] and not x['is_symlink'] for x in local) and not any(x['matches'] for x in patterns)
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python';rc=1
try:
    for label,cmd,body in [('absence_vpn_nvidia','nvidia-smi',None),('absence_vpn_remote','nice -n 19 ionice -c2 -n7 '+py+' -B -',q.read_bytes())]:
        save(label+'.argv.json',dict(argv=ssh+[cmd],input_sha256=None if body is None else hashlib.sha256(body).hexdigest()))
        with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
            done=subprocess.run(ssh+[cmd],input=body,stdout=out,stderr=err,timeout=90)
        save(label+'.exit.json',dict(rc=done.returncode));assert done.returncode==0,(label,done.returncode)
    rows=json.loads((R/'absence_vpn_remote.stdout.txt').read_bytes())
    save('P2_CREATION_INVENTORY_RESULT.json',dict(local=local,patterns=patterns,remote=rows,local_absent=all(not x['exists'] and not x['is_symlink'] for x in local),remote_absent=all(not x['exists'] for x in rows['paths']),dynamic_families=plan['dynamic_families'],plan_sha256=sha(R/'P2_CREATION_INVENTORY_PLAN.json'),transport_continuation=True))
    assert all(not x['exists'] for x in rows['paths']),'remote target exists; stop without run'
    rc=0
finally:
    after={p:sha(Path(p)) for p in before};save('absence_vpn.after.json',dict(scripts=after,unchanged=before==after,rc=rc));assert before==after
print(json.dumps(dict(passed=True,local_paths=len(local),remote_paths=len(rows['paths']),P2_started=False)))
