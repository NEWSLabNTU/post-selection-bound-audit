"""PC-only. Parse inactive scripts, never import or execute any target."""
from pathlib import Path
import ast,hashlib,re
Z=Path(__file__).resolve().parent
T=Z.parents[5]
out=(Z/'records/delta_static.txt').open('x',encoding='utf8')
def eq(n,a,b):
    print(n,'observed',a,'expected',b,file=out,flush=True)
    if a!=b:raise ValueError(n)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    raw=p.read_bytes()
    eq(p.name,sha(raw),h)
    return raw
def field(tree,k):
    return next(n.value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==k)
pin(T/'cl1330_keyan10/wf/local_chain2.py','9c220092a1c4bc0780d4297bf7cd29d5f1e6adb031972414953e2ffd42c4966d')
prior=pin(T/'cl1330_keyan10/records/wf_chain02.txt','5a35bc903cc6940348594608f1059f5ec74a779f76ad2675e9eeb500af37592d')
eq('prior summary',prior.splitlines()[-1].startswith(b'PASS.'),True)
policy=ast.parse(pin(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'))
def code(raw):
    s=raw.decode()
    eq('LF only','\r' in s,False)
    eq('launcher header',s.splitlines()[:3],['set -eu','umask 077',"/usr/bin/python3 -IBS -  <<'WFCODE'"])
    eq('heredoc',s.splitlines().count('WFCODE'),1)
    eq('end',s.endswith('\nWFCODE\n'),True)
    for k in ('DENY','RM'):
        eq(k,re.search(ast.literal_eval(field(policy,k).args[0]),s) is None,True)
    return ast.parse('\n'.join(s.splitlines()[3:-1]))
pins=pin(Z/'CANDIDATES.sha256','559c02be138cfa5af52503143096a4057727eddb2ffbf6e6a3fb003fcdea4c29')
files={n:pin(Z/n,h) for h,n in (l.split('  ') for l in pins.decode().splitlines())}
eq('frozen count',len(files),15)
stage=code(pin(Z/'add_adm02.sh','71b7e75e748e67fe305493ac59c75e39575a4584e27f14276e039a76d1decafd'))
delta=code(pin(Z/'site_delta.sh','9f52ebda4dc81abac16b31f8812f0429f003b2d526f944bf92938db17cc09225'))
data=ast.literal_eval(field(stage,'raw').func.value).encode('utf8')
eq('exact deployment bytes',data==files['entry_adm02.py'],True)
eq('deployed',sha(data),ast.literal_eval(field(stage,'h')))
eq('delta pin',sha(data) in (Z/'site_delta.sh').read_text(encoding='utf8'),True)
ast.parse(data)
arm=ast.literal_eval(field(delta,'arm'))
status=ast.literal_eval(field(delta,'status'))
ast.parse(arm)
ast.parse(status)
eq('dispatch acknowledgment',files['dispatch_adm02.py'].endswith(arm.encode()),True)
for n in ('06','07','08'):
    eq('status '+n,files['status'+n+'.sh'].endswith(status.encode()+b'WFCODE\n'),True)
print('PASS static only. No remote or branch execution.',file=out)
print('PASS static only.')
