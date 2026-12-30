"""Offline single-frame receiver. No file or network operations or authority creation."""
from datetime import datetime, timedelta
import json, re
from types import ModuleType

def need(ok, label):
    if not ok:
        raise ValueError(label)

def obj(b):
    def pairs(rows):
        d=dict(rows)
        need(len(d)==len(rows),'duplicate_key')
        return d
    return json.loads(b.decode('utf-8'),object_pairs_hook=pairs)

def exact(a,b):
    return type(a) is type(b) and a==b

def envelope(pack,parts,command,raw,pin,files,terminal,number,start,until):
    pack.fixed(parts,'C3895')
    need(pack.sha(raw)==pin and pack.MARK not in raw,'unreleased')
    need(command==terminal['cmd']==pack.COMMAND,'command')
    need(set(files)=={'request.txt','meta.json','stdout.txt','stderr.txt'},'files')
    m=obj(files['meta.json'])
    need(set(m)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()),'metadata')
    need(type(number) is int and number>0 and exact(m['n'],number) and m['host']=='10.4.42.241','number')
    times=[datetime.fromisoformat(x) for x in (start,m['start'],m['end'],until)]
    a,b,c,d=times
    need(all(x.utcoffset()==timedelta(hours=8) for x in times) and a<=b<=c<d,'window')
    need(exact(terminal['exit_code'],0) and exact(m['rc'],0),'exit')
    need(m['request_sha256']==pin and files['request.txt']==raw.replace(b'\n',b'\r\n'),'request')
    out=files['stdout.txt']
    need(files['stderr.txt']==b'' and m['stderr_sha256']==pack.sha(b''),'stderr')
    need(m['stdout_sha256']==pack.sha(out),'stdout')
    need(terminal['output'].replace('\r\n','\n').encode('utf-8')==
         out+('\n[ssh_log] #%d host=10.4.42.241 rc=0\n'%number).encode(),'terminal')
    return m,out

def receive(pack,parts,*,draft_pin,real,real_pin,request_pin,command,
            files,terminal,number,start,until):
    """Holder supplies the named path, approved pins, channel records and slot independently."""
    raw=pack.bind(pack.template(parts),draft_pin,real,real_pin)
    m,out=envelope(pack,parts,command,raw,request_pin,files,terminal,number,start,until)
    cfg=pack.config(parts)[0]
    need(len(out)<=131072 and out.count(b'\n')==1 and out.endswith(b'\n'),'frame')
    r=obj(out)
    need((json.dumps(r,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()==out,'encoding')
    need(set(r)==set('kind scope begin_ns end_ns control disks log_meta runtime_observed authorization'.split())
         and r['kind']=='P06_JOIN_30J' and r['scope']==pack.SCOPE and type(r['scope']['seed']) is int
         and r['authorization'] is False,'scope')
    def load(k):
        mod=ModuleType(k)
        exec(compile(pack.fixed(parts,k),k,'exec',dont_inherit=True),vars(mod))
        return mod
    admin,rx=load('C5046'),load('C6111')
    route=dict(parents=cfg['parents'],control=cfg['control'],interpreter=cfg['python'])
    compact=rx._disks(admin,route,r['disks'])
    rx._runtime(admin,route,r['runtime_observed'])
    need(r['runtime_observed']==cfg['runtime'],'runtime_delta')
    for point in r['disks']['rounds']:
        for p in point['parents'].values():
            need(re.fullmatch('[0-9a-f]{64}',p['underlying'][0]),'device_identity')
    n0,n1=(p['at_ns'] for p in compact['rounds'])
    need(type(r['begin_ns']) is int and type(r['end_ns']) is int
         and 0<r['begin_ns']<=n0<n1<=r['end_ns'],'sample_time')
    begin,end=(datetime.fromisoformat(x) for x in (start,until))
    def ns(t):
        t=t.astimezone(begin.tzinfo)
        return int(t.replace(microsecond=0).timestamp())*10**9+t.microsecond*1000
    need(ns(begin)<=r['begin_ns'] and r['end_ns']<ns(end),'sample_window')
    c=r['control']
    need(set(c)==set('real dev inode owner mode writable searchable attempt_absent'.split())
         and c['real']==cfg['control'] and exact(c['dev'],compact['control_dev'])
         and all(admin.amount(c[k]) for k in ('inode','owner','mode')) and c['inode']>0
         and c['mode']<=0o7777 and all(c[k] is True for k in ('writable','searchable','attempt_absent')),
         'control')
    meta=dict(r['log_meta'])
    need(meta.pop('regular',None) is True and meta['real']==real, 'log_metadata')
    rx._meta(admin,meta)
    origin='P06_JOIN_30J/'+str(number)+'/'+m['stdout_sha256']
    packets={k:dict(scope=dict(pack.SCOPE),recipient=rx.RECEIVER,kind=k,origin=origin,body=r[k])
             for k in ('disks','runtime_observed','log_meta')}
    # No self-receipt. Initial, costs and independent projection pins are custodian inputs.
    return dict(packets=packets,control=c,interval_ns=(r['begin_ns'],r['end_ns']),
                compact=compact,origin=origin,authorization=False)

def final_inputs(pack, result, scope, request_digest, *, approved_scope, approved_request):
    """For external review_first only, after approval and exact readback. No issuance."""
    need(result['authorization'] is False and scope==approved_scope
         and set(scope)==set(pack.SCOPE)|{'issue','lease'} and type(scope['seed']) is int
         and all(scope[k]==v for k,v in pack.SCOPE.items())
         and all(type(scope[k]) is str and scope[k].strip() for k in ('issue','lease')), 'final_scope')
    need(type(request_digest) is str and re.fullmatch('[0-9a-f]{64}',request_digest)
         and request_digest==approved_request,'final_request')
    packets=result['packets']
    raw=dict(packets['disks'],scope=dict(scope))
    sample=dict(result['compact'],scope=dict(scope),origin=result['origin'],
                log_meta=packets['log_meta']['body'],runtime=packets['runtime_observed']['body'],
                request=request_digest)
    return raw,sample
