"""One local delta check. No orders, site or actual inputs. Do not run the station program."""
import ast,os,sys,json,hashlib,subprocess,re
from pathlib import Path
D=Path(__file__).resolve().parent
X=D.parent/'step_30h_origin'
T=D.parents[2]
def need(t):
    if not t:raise ValueError('structure')
def bound(p,h):
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def fail(f):
    try:f()
    except ValueError:return
    raise ValueError('unexpected acceptance')
p={"request_h.py":"d893adda5a21558199daef5f3d9ff91ee63be96238ea96dfa97bb65d76774645","order_h.py":"ed41db4f10cfbc5a2549586e43d3198422708981cd5b2130ead7e27509b16b3c","contract_h.py":"8615d4925ad1a19280a3f22dda50ad6dd758522c84366527eeb0d97877ae2c50","launch_h.sh":"1cd7da983a872e96f5bff6bc0a2af206e4d0b71a5cb103afc33fde68314239b6","seed_h.sh":"d5fbaf34d6d85386d66a896fdf6b9edab2de8e7633504f4a12749fdfb712eeba"}
for f,h in p.items():bound(X/f,h)
src=bound(D/'acceptance06.py','baae8df9cbb681d12fdcfa3ba36b7bd3e1f770f19fc41627d8f98772898c77ca')
ask=bound(D/'REQUEST_S3_06.json','44b37008c8ba89cf1a5be121ba17906a707afc71a394d5221f4f6724c60b4125')
sh=bound(D/'site06.sh','4ddcc08a760a7c1cd585ae59e63d5678ab5564c1914e7f01c3dbea8d548c0c63')
wrapper=bound(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
def shape(a):
    need(a['role']=='06' and set(a['originals'])=={'read_set','registry'} and
         a['limits']==dict(responses=1,pc_source_opens=0,site_queries=0,target_opens=0,
                           artifact_transfers=0,downstream_release=False))
req=json.loads(ask)
shape(req)
fail(lambda:shape(dict(req,role='07')))
print('single role and two administrative references only; role substitution rejected')
sys.path.insert(0,str(D.parent))
import step_30h_origin.order_h as order
import step_30h_origin.request_h as request
import step_30h_origin.contract_h as contract
for m in (order,request,contract):
    need(Path(m.__file__).resolve()==X/Path(m.__file__).name)
ns={'__name__':'local_delta'}
exec(compile(src,'acceptance06.py','exec'),ns)
need(order.PROGRAM==req['program_sha256'] and order.SCOPE==req['scope_sha256'])
need(ns['public_state']('NO_CONFIRMED_HOLDING')=='NO_CONFIRMED_HOLDING')
need(ns['public_state']('internal-detail')=='HOLD')
need(ns['public_state']('READY_IN_DOMAIN')=='READY_IN_DOMAIN')
fail(lambda:ns['keeper06'](verified_disposition='USE_NOT_VERIFIED',sources=None,checks=None,
       gates=None,seals=None,program_bytes=None,mode=None,first=None))
need(ns['SHELL']==p['seed_h.sh'] and p['launch_h.sh']==request.LAUNCHER)
print('status allowlist, missing use, package, method and shell binding fit')
def check(script):
    text=script.decode('ascii')
    need(text.splitlines()[1].startswith('nvidia-smi ') and text.count('/bin/bash ./launch_h.sh 06 "$approved"')==1)
    need('keeper/06.json' in text and 'orders/06.approved' in text)
    need(not any(x in text for x in ('S3_READ_SET','REGISTRY_241','pickle','ssh ', 'cat ', 'set -x')))
    need(re.findall('[0-9a-f]{64}',text)==[request.LAUNCHER])
    found=set()
    for x in ast.parse(wrapper).body:
        if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id in ('DENY','RM'):
            found.add(x.targets[0].id)
            need(not re.search(ast.literal_eval(x.value.args[0]),text))
    need(found=={'DENY','RM'})
check(sh)
fail(lambda:check(sh.replace(b'launch_h.sh 06',b'launch_h.sh 07')))
print('exact role, no private digests in script and unchanged wrapper patterns fit; command substitution rejected')
env={k:v for k,v in os.environ.items() if k.upper() not in ('ENV','BASH_ENV','SHELLOPTS','BASHOPTS') and not k.startswith('BASH_FUNC_')}
rc=subprocess.run([sys.argv[1],'--noprofile','--norc','-n'],input=sh,env=env,timeout=15).returncode
need(rc==0)
print('Git Bash -n on new site06.sh bytes only, rc',rc)
