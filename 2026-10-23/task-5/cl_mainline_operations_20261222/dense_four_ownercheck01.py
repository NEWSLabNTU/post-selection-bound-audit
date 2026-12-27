"""Owner-only local check of the one accepted projection. No SSH, no new files."""
from pathlib import Path
import datetime,hashlib,json,os,re,sys,types
assert __debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode
T=Path(__file__).resolve().parents[1]
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
V=D/'four_pc01'
MAIN=Path(__file__).resolve().parent
PIN='7dbcdbb0322a94b46c9af4513cc1df42d2877030d7ba52d6df7a7ac9499c24a1'
REQ='cc10ff274612c00b8a5936e681147ea06b4f47c3d924fa6d1d4e13614ca59dea'
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    b=p.read_bytes()
    assert sha(b)==h
    return b
def load(p,h,k):
    assert k not in sys.modules
    m=types.ModuleType(k);m.__file__=str(p)
    sys.modules[k]=m
    exec(compile(checked(p,h),str(p),'exec'),m.__dict__)
    return m
f=load(V/'four.py','024a49efdc6b4673e15ff848066dfedeebc652692f4727950be290efdeec751a','four')
v=load(V/'validate.py','0924d4a62fc238eec2370ce8f3c1629734eafbbffcd1467af5f0e8b040a6b15f','validate')
def decode(b,wire,pin):
    assert sha(b'FOUR '+b+b'\n')==wire
    obj=f.parse(b,'envelope')
    assert f.canon(obj)==b and set(obj)=={'attempt','extraction','binding','groups'}
    assert obj['attempt']==f.ATTEMPT and obj['extraction']==f.ID and obj['binding']==pin
    g=obj['groups']
    assert v.accepted(g)
    return g
def owner(n,mh,wh,h):
    assert n.isdecimal() and int(n)>10469 and all(re.fullmatch('[0-9a-f]{64}',z) for z in (mh,wh,h))
    checked(MAIN/'DENSE_FOUR_ISSUE_20261222_r3.md','39d81b837c55532952d9324467adae14c6a81d161bc7e9bbca4097f14406d38e')
    checked(MAIN/'CLAIMS_DENSE_FOUR_ISSUE_20261222_r3.txt','baafc251841aed52998e633fd49f2fd025ed2618d518c81d75b525596cb4253d')
    a=load(T/'cl1330_keyan10/t1/exit_custody/owner_only.py','25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064','acl')
    a.identity()
    e=D/f.ID
    u=T/'cl131_post_seed2_tools/phase_b/ssh_log'/(n+'_10.4.42.241')
    for base in [e,u]:
        a.hold(base)
        a.private(base,True)
    m=u/'meta.json'
    x=e/'four.json'
    for p in (m,x):a.private(p,False)
    log=json.loads(checked(m,mh))
    assert log['n']==int(n) and log['host']=='10.4.42.241' and log['rc']==0
    assert log['stderr_sha256']==sha(b'') and log['request_sha256']==REQ and log['stdout_sha256']==wh
    assert datetime.datetime.fromisoformat(log['start'])<=datetime.datetime.fromisoformat(log['end'])
    g=decode(checked(x,h),wh,PIN)
    for p in (m,x):a.private(p,False)
    return g
def inspect_groups(g):
    r,t,d,a=[g[k] for k in ('ratios','transfer','diagnostics','arms')]
    missing=[]
    def have(v):
        return v is not None and not (isinstance(v,dict) and (v.get('suppressed') or v.get('state') in ('suppressed','incomplete')))
    def seen(k,v,names):
        if not have(v):
            missing.append(k)
        elif names:
            for field in names:
                if v.get(field) is None:missing.append(k+'.'+field)
    for s in f.GROUPS:
        for k,v in r[s].items():
            fields=('point','band') if s=='joint' else (('point','interval') if k in f.PL else ('value','ci95'))
            seen(s+'.'+k,v,fields)
        for k,v in a[s].items():seen(s+'.'+k,v,('point','A95'))
    for k,v in t['directions'].items():
        seen(k+'.mean',v['mean'],('value','P95','P9875'))
        for name in ('H','ratio'):seen(k+'.'+name,v[name],())
    for k,v in t['T'].items():seen(k+'.T',v,('point','A98'))
    for group in d.values():
        for k,entry in group.items():
            for name,val in entry.items():seen(k+'.'+name,val,())
    return dict(missing=missing,pairs_missing=t['missing_pairs'],directions=len(t['directions']),shared=len(d['shared']),
                arms=[len(a[s]) for s in f.GROUPS],ratio_keys=[len(r[s]) for s in f.GROUPS])
def highlights(g):
    r,t,d,a=[g[k] for k in ('ratios','transfer','diagnostics','arms')]
    return {'ratios_joint':r['joint'],
            'donor_support':{s:{k:{field:(r[s][k] or {}).get(field) for field in ('support','empty_pool','state')} for k in ('native_donor','swap_donor')} for s in f.SEEDS},
            'T_by_target':t['T'],'descriptive_ranks':{k:[x['rank_replaceable'],x['rank_within'],x['excluded']] for k,x in d['shared'].items()},
            'transfers':{k:[(x['mean'] or {}).get('value'),x['ratio']] for k,x in t['directions'].items()},
            'joint_F0':{k:[(x or {}).get('point'),(x or {}).get('A95')] for k,x in a['joint'].items()}}
def synthetic():
    pc=load(V/'receive.py','32154fe88653e3ad968acad03aaafba6ca7b9ff8008a9e57dbf70f5ff91305d5','receive')
    x=load(V/'synthetic.py','a95865e6fb335e3ded391f403e5e53d9608d72e2fbf184849037aaf8fc0567f7','fixture')
    g=x.verify(x.BLOBS)
    b=f.canon(dict(attempt=f.ATTEMPT,extraction=f.ID,binding=x.BIND,groups=g))
    w=sha(b'FOUR '+b+b'\n')
    assert decode(b,w,x.BIND)==g and inspect_groups(g)['missing']==[]
    assert x.CANARY not in json.dumps(highlights(g))
    for args in [(b,w,PIN),(b[:-1],w,x.BIND),(b,REQ,x.BIND)]:
        try:decode(*args)
        except Exception:pass
        else:raise AssertionError()
    g['arms']['joint']['M1']=None
    assert inspect_groups(g)['missing']==['joint.M1'] and highlights(g)['joint_F0']['M1']==[None,None]
    print('PASS synthetic packet, identity mismatch, truncation, wire mismatch, absent arm retained as missing, no original result or receiver.')
if __name__=='__main__':
    if len(sys.argv)==1:synthetic()
    else:
        try:
            g=owner(*sys.argv[1:])
            print(json.dumps([inspect_groups(g),highlights(g)],ensure_ascii=True,allow_nan=False,separators=(',',':')))
        except Exception:
            print('HOLD: local receipt')
            raise SystemExit(2)
