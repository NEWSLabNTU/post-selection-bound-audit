"""Evidence on the PC only. No access to workers, storage services or private products."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib, json
T=Path(__file__).resolve().parents[1]
S=T/'cl1330_keyan10/ndp/s5_staged'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
name='E9-S5-125705-a01-r3'
sha=lambda x:hashlib.sha256(x).hexdigest()
pack=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def check(k,x,w):
    print(k,repr(x),'expected',repr(w))
    assert type(x)==type(w) and x==w
def at(t):
    sec,nano=divmod(t,10**9)
    return datetime.fromtimestamp(sec,timezone(timedelta(hours=8))).strftime('%F %T')+'.%09d'%nano
def read(n,mh,oh,rc):
    d=L/(str(n)+'_10.4.42.241')
    m=(d/'meta.json').read_bytes()
    check(str(n)+' meta',sha(m),mh)
    a=json.loads(m)
    check('identity',(a['n'],a['host'],a['rc']),(n,'10.4.42.241',rc))
    check('original request',sha((d/'request.txt').read_bytes().replace(b'\r\n',b'\n')),a['request_sha256'])
    check('request pin',a['request_sha256'],'d3f83aec1f0a1c85b48b2a88c4354b0208810defd3bfce32dd8524c653b7cdcd')
    g=(d/'stdout.txt').read_bytes()
    check('response',sha(g),a['stdout_sha256'])
    check('response pin',sha(g),oh)
    e=(d/'stderr.txt').read_bytes()
    check('error channel',sha(e),a['stderr_sha256'])
    if rc:check('observer error',sha(e),'ea2a8496ef0da26ac9c9b681721b2e912ffe77e8e6e43a2dff8242fac9bba4bf')
    else:check('no error',len(e),0)
    r=json.loads(g)
    check('attempt',r['attempt'],name)
    check('canonical',pack(r)+b'\n'==g,True)
    print(n,'observed start',a['start'],'internal',at(r['at_ns']),'administrative end',a['end'])
    return r
a=read(10463,'888e83a66f7cd080bcfb4bd25c1908915014c7eb6fbb337405ec2c6ced728d5d','8dc32d354cd345769a9414b47205cf39005a5ab5a2442cf5bca54d51601d23eb',0)
b=read(10477,'75bc87cf4e1962e71c3065856ff00ac82167be6cf7bbe903f84eb7a2f37fc6e0','8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c',1)
for k in ('context','attempt','grant_sha','p0','decision','used','last_capacity'):
    check(k+' retained',a[k]==b[k],True)
grant=(S/name/'grant.json').read_bytes()
check('grant',sha(grant),b['grant_sha'])
g=json.loads(grant)
check('context',sha(pack(g['scope'])),b['context'])
pkg=(S/'code/FILES.json').read_bytes()
check('package',sha(pkg),g['scope']['package_sha256'])
pins=json.loads(pkg)
for fn in ('parent.py','lane.py','site_resources.py','site_entry.py','bridge.py','admission.py','first_bucket.py'):
    check(fn,sha((S/'code'/fn).read_bytes()),pins[fn])
check('first observation',a['state'],'no_outer_exit_yet')
check('later observation',b['state'],'stopped_or_inconsistent')
check('capacity file',b['last_capacity']['file'],'capacity_001453.json')
check('T1 handed back',b['last_capacity']['returns']['release_T1.json'],'18c262c3ec43f5e5b1dff3910ebd9ef8fc36619ae49bf322a92b108f506d27ed')
check('no recorded closure','closed' not in b and 'closed.json' not in b['sha'],True)
check('launched',set(b['used']),{'1','2','3'})
check('recorded exits',set(b['exits']),set(b['used']))
check('outer',(b['outer']['pid'],b['outer']['tick'],b['outer']['rc']),(502437,43314557,1))
check('previously finished',b['stopped']['finished'],[])
check('not issued',b['stopped']['unstarted'],list(range(4,20))+[0])
check('outer reason',b['stopped']['reason'],'ValueError')
def hrow(parts):
    return sha(pack(dict(context=b['context'],attempt=name,**parts))+b'\n')
check('stop event',hrow(b['stopped']),b['sha']['stopped.json'])
for i,state in [(1,'phase'),(2,'running'),(3,'running')]:
    v=b['exits'][str(i)]
    check(str(i)+' identity and outcome',(v['pid'],v['rc'],v['state'],v['error'],v['done']),(b['used'][str(i)]['pid'],1,state,None,None))
    f='b%02d.exit.json'%i
    check(f+' cleanup format',hrow(dict(v,bucket=i)),b['sha'][f])
    check(f+' ordinary finish format matches',hrow(dict(v,bucket=i,packet_sha=None))==b['sha'][f],False)
    print(f,'written after join',at(v['at_ns']))
print('capacity observed',at(b['last_capacity']['at_ns']),'io_clear',b['last_capacity']['io_clear'])
print('stopped',at(b['stopped']['at_ns']),'outer',at(b['outer']['end_ns']))
print('record gap ns',b['stopped']['at_ns']-b['exits']['1']['at_ns'])
print('Exit records reproduce the cleanup branch. No first-fault order, source line or scientific delivery is established.')
