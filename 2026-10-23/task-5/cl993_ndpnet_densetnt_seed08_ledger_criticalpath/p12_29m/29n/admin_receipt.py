"""Read back only this request's administrative record, never any index or other run."""
from pathlib import Path
import json
from hashlib import sha256
D=Path(__file__).resolve().parent
folder=D.parents[2]/'cl131_post_seed2_tools/phase_b/ssh_log/12820_10.4.42.241'
def ok(k,x,y):
    print(k,'observed=',x,'expected=',y,flush=True)
    if x!=y: raise ValueError(k)
meta=json.loads((folder/'meta.json').read_bytes())
out=(folder/'stdout.txt').read_bytes()
err=(folder/'stderr.txt').read_bytes()
req=(folder/'request.txt').read_text(encoding='utf8').encode('utf8')
ok('number',meta['n'],12820)
ok('same host',meta['host']=='10.4.42.241',True)
ok('request',sha256(req).hexdigest()==meta['request_sha256']=='20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6',True)
ok('out',sha256(out).hexdigest()==meta['stdout_sha256'],True)
ok('err',sha256(err).hexdigest()==meta['stderr_sha256'],True)
ok('wrapper', (D/'records/admin_sent.post').read_text(encoding='utf-8').splitlines()[-2:],
   ['[ssh_log] #12820 host=10.4.42.241 rc=0','wrapper exit observed=0 expected=0'])
ok('remote',meta['rc'],0)
print('time',meta['start'],meta['end'])
ok('err length',len(err),0)
roles=['native','cache','features']+[str(s)+'.'+k for s in (20261006,20261007,20261008) for k in ('manifest','index','stream')]
want=dict(job='P12-DenseTNT-29N',close=True,software=True,opened_members=0,
          regular=dict.fromkeys(roles,True),provenance_verified=False,scope='admin-only')
ok('one exact status',out==(json.dumps(want,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'),True)
print('ADMIN 12820 ten code and one close, twelve metadata only, no product opens')
