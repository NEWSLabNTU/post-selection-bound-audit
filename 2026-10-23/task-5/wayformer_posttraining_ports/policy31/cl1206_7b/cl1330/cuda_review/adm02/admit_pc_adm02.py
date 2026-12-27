"""Materialize one reviewed plaintext request. No SSH. Use only after prelog, review and PC release."""
import sys,json,hashlib,shlex,re,importlib.util
from pathlib import Path as P
Z=P(__file__).resolve().parent
T=Z.parents[5]
def need(ok):
    if not ok:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(sha(b)==h)
    return b
src=checked(Z/'dispatch_adm02.py','9965e84ee8e4ccb9be44c0d0088ef9d178a1f789216cf12423fca19fdad73540')
compile(src,'dispatch_adm02.py','exec')
tool=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
checked(tool,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
spec=importlib.util.spec_from_file_location('ssh_log',tool)
policy=importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)
need(sys.flags.isolated and sys.flags.dont_write_bytecode)
seed,filename,approval_sha,ticket_sha=sys.argv[1:]
need(seed in ('20261006','20261007','20261008') and re.fullmatch('[A-Za-z0-9_.-]+',filename))
a='wf'+seed+'_a01'
approval=checked(T/'cl_mainline_wf241_final_20261220'/filename,approval_sha)
ticket=checked(T/'cl1330_keyan10/wf/out_adm02'/(a+'.ticket.json'),ticket_sha)
t=json.loads(ticket)
need(t['attempt']==a and t['seed']==int(seed) and t['approval_sha']==approval_sha)
need(ticket.count(b'\n')==1 and ticket.endswith(b'\n') and approval.endswith(b'\n'))
cmd=shlex.join(['/usr/bin/python3','-IBS','-c',src.decode(),seed,ticket_sha,approval_sha])
data=ticket+approval
need(b'WF_ADMISSION_DATA' not in data and b'\r' not in data and b'\x00' not in data)
raw=b"set -eu\numask 077\n"+cmd.encode()+b" <<'WF_ADMISSION_DATA'\n"+data+b"WF_ADMISSION_DATA\n"
need(not policy.DENY.search(raw.decode()) and not policy.RM.search(raw.decode()))
p=Z/(a+'.sh')
with p.open('xb') as f:need(f.write(raw)==len(raw))
need(p.read_bytes()==raw)
print(p,sha(raw))
