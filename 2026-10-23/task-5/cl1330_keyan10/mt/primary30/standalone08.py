"""Offline issuance only for the unused 139 order comparison on 08. No remote operations."""
from pathlib import Path
import hashlib, json, os, sys, time

P = Path(__file__).resolve().parent
M = P.parents[2]/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
L = M/'link08prod'
D = M/'order139s08'
AUTH = '99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562'
OLD = 'f103d4e107232e9b6147450159c84213bf0ae628666fd1ab3a82085ae0d09aed'
TICKET = P/'grant_s08.json'

def need(ok, name):
    if not ok: raise ValueError(name)

def digest(b):
    return hashlib.sha256(b).hexdigest()

def read(p, pin):
    b=p.read_bytes()
    need(digest(b)==pin,p.name)
    return b

def wire(x):
    return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()

def evidence():
    read(P/'DELEGATED_139_08.txt',AUTH)
    read(P/'grant139.py','6891b7a963a236b0f70a257efe3239f337f3652e36977c7e528cf273750878dc')
    old=json.loads(read(P/'grant139.json','73d7b93c43d9664bfe3ed748991ece5bb5a9a193f44f5992c08b3142dee18f1e'))
    need(old['seed']=='07_then_08' and old['package']==OLD,'predecessor')
    stop=read(L/'order139_collect07_return_0847.out','da8dca4293ee91eeb2354a4714c0eecf16f26da716aa7ba1df1fd27626c9f044').splitlines()
    rc=json.loads(read(L/'order139_collect07_return_0847.status','0295b186820e7ad3d23f215dcb887e92a8808c4da7b46bd9ad29ecfe32f9c451'))
    need(rc[2]==1 and stop[1].startswith(b'CHAIN 1 EXIT 1 ') and stop[2].startswith(b'HOLD '),'07 hold')
    need(json.loads(stop[2][5:])['phase']=='formal_produce','phase')
    read(L/'order139_diag07_0847.out','2d8bca7c5bae125af1cbad6646f3447160dedd24dd79e1870aab1873fd12dff5')
    status=json.loads(read(L/'order139_env08proj.status','79ba8064ac574c586afb5b660a57c7f257a5e43878f40e886b284dea278a45af'))
    need(status[0]<=status[1] and status[2]==0 and not (L/'order139_env08proj.err').read_bytes(),'preflight')
    libs=json.loads(read(L/'order139_env08proj.out','482f5d8b0b8d7cff9bd8e37a2db2680bf1ffcb01eadf89016f5b289f7fcc27ba'))
    need(all(k.endswith('.same') and not v['lines'] for k,v in libs.items()),'library source')
    need(sum(v['count'] for v in libs.values())==336 and libs['nss_sss.unlisted.same']['count']==1,'08 only')
    need(sum(v['count'] for k,v in libs.items() if '.pinned.' in k)==311,'environment manifest')
    snap=json.loads(read(L/'order139s08_admit.out','145f6249146ae1712c07b1fd3ff696f9b05f41fd093ec32771964669e228173d'))
    adm=json.loads(read(L/'order139s08_admit.status','b1d4d62117a7ff8abf4040711c3398e2ddbac197806b511f2be5f1ffa81e9898'))
    need(adm[0]<=adm[1] and adm[2]==0 and not (L/'order139s08_admit.err').read_bytes(),'administration')
    need(snap['unused'] is snap['old_hold'] is snap['environment'] is True and snap['old_exit']==1,'old chain')
    need(snap['c_phase']=='active' and snap['net_after24']==snap['available']-24*2**30,'reservation')
    # This snapshot authenticates the handover. The on-host admission before each START is mandatory.
    return old

def build(package):
    need(package=='706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55','reviewed S08')
    old=evidence()
    sys.path.insert(0,str(P))
    import grant139 as base
    # Reuse reviewed original schedule, never its ticket or its seed selector.
    a=base.files(M/'order139r2',OLD)
    b=base.files(D,package)
    unchanged=set(a)-{'wire.py','install.py','supervisor.py','concurrent139.py','worker.py','collect.py'}
    need(all(b.get(k)==a[k] for k in unchanged),'scientific code')
    derived=base.bind(D.name,package)
    for k in ['from_ns','until_ns','c_live_until_ns','k6_active','other_ram_bytes','other_gpu_mib']:
        need(derived[k]==old[k],k)
    need(derived['from_ns']<=time.time_ns()<derived['until_ns'],'time')
    return wire(dict(derived,seed='08',attempt='ORDER139S08',delegated=AUTH))

if __name__=='__main__':
    action,package=sys.argv[1:]
    need(action in ('check','issue'),'operation')
    raw=build(package)
    if action=='issue':
        with TICKET.open('xb') as f:
            need(f.write(raw)==len(raw),'write')
            f.flush()
            os.fsync(f.fileno())
        read(TICKET,digest(raw))
    print(action, digest(raw))
