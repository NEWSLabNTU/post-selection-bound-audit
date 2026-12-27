"""Local matching of #10360 launch against the #10477 stop. No remote calls."""
from pathlib import Path
import hashlib,json,sys
from datetime import datetime,timedelta,timezone
assert __debug__ and sys.flags.isolated and sys.flags.dont_write_bytecode
T=Path(__file__).resolve().parents[1]
R=T/'cl131_post_seed2_tools/phase_b/ssh_log'
S=T/'cl1330_keyan10/ndp/s5_staged'
X=T/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_s5'
Z=X/'staged_pc/receive_241_b'
pack=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode()+b'\n'
H=lambda v:hashlib.sha256(v).hexdigest()
def eq(k,u,v):
    print(k,'actual',u,'expected',v)
    assert u==v
def get(p,h):
    b=p.read_bytes()
    eq(p.name,H(b),h)
    return b
q='E9-S5-125705-a01-r3'
r=R/'10360_10.4.42.241'
m=json.loads(get(r/'meta.json','aab5527ad39e432aefa6f6855ce7539866e1d0f8a3b794a3c39064ded3e2effd'))
eq('start',(m['rc'],m['host'],m['n']),(0,'10.4.42.241',10360))
get(Z/'prepare.py','556eb445cf5f159f33c402d7b7ba09a59b4c1343ae703f65112464e6229f2420')
get(X/'site_final_pc/receive_241/remote.py','6dbbba0676c5c1e4a7248581db1432ad2df7c43e1ff9e412d72919ba848de083')
req=get(Z/q/'accept_once.sh','ab1be6d3602ef3aa626895f7e5ca156da793d613be01f4f19941928e19ba0a58')
eq('executable bytes',H(req),m['request_sha256'])
eq('logged LF normalized',H((r/'request.txt').read_bytes().replace(b'\r\n',b'\n')),H(req))
v=get(r/'stdout.txt','28fdb2cf6e8c52578ebbc67ff125fd298b2a7a8f82d9d0de7cba3c760de58641')
eq('launch record',H(v),m['stdout_sha256'])
a=json.loads(v)
b=json.loads(get(R/'10477_10.4.42.241/stdout.txt','8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c'))
eq('identity',(a['attempt'],a['context'],a['grant_sha']),(q,b['context'],b['grant_sha']))
g=json.loads(get(S/q/'grant.json',a['grant_sha']))
for file,field in [('START_S5.md','request_sha256'),('DELEGATED_S5_EXECUTE.txt','owner_sha256'),('DELEGATED_S5_STAGED.txt','delta_sha256')]:
    get(S.parent/file,g['scope'][field])
for key in ['supervisor','supervisor_tick','pid','tick','launch_ns']:
    eq(key,b['outer'][key],a[key])
eq('outer exit record reconstituted',H(pack(dict(a,rc=b['outer']['rc'],end_ns=b['outer']['end_ns']))),b['sha']['outer.exit.json'])
elapsed=b['outer']['end_ns']-a['launch_ns']
assert elapsed>0
print('outer runtime ns',elapsed)
left=g['ticket']['end_ns']-b['outer']['end_ns']
assert left>g['ticket']['reserve_ns']+b['decision']['forecast']['step_ns']
print('ticket ns left',left,'expected greater than reserve + step',g['ticket']['reserve_ns']+b['decision']['forecast']['step_ns'])
print('The outer record is the original task, not the later observer. No inference as to first-fault cause.')
