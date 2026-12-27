"""PC input to the approved original 139 parent. One grant, conditions checked on the server."""
import hashlib,json,os,re,sys,time
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parents[2]
MT=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
L=MT/'link08prod'
def check(ok,why):
    if not ok:raise ValueError(why)
def H(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    b=p.read_bytes()
    check(H(b)==h,p.name)
    return b
def files(d,h):
    pairs={}
    for row in exact(d/'FILES',h).decode('ascii').splitlines():
        pin,f=row.split('  ')
        check(Path(f).name==f and f not in pairs,f)
        exact(d/f,pin)
        pairs[f]=pin
    return pairs
def bind(folder,package):
    check(re.fullmatch('[A-Za-z0-9_]+',folder) and re.fullmatch('[a-f0-9]{64}',package),'id')
    old=files(MT/'orderhigh','b9c9e065cca9ec70590a87c25f50188fe09a0e1837cd0c98755dbc7af991d17e')
    cur=files(MT/folder,package)
    for f in ['ORDER_HIGH.md','OWNER_ORDER_HIGH.md','FORMAL_SHARD_FIELDS.json','verify_order.py','verify_ordercert.py','original.py','BINDINGS.tsv','construct.py']:
        check(old[f]==cur[f],f)
    for f in ['ORDER_HIGH.md','OWNER_ORDER_HIGH.md']:
        exact(P/f,cur[f])
    check('concurrent139.py' in cur,'139')
    print('members',len(cur),'delta vs 06',sorted(f for f in set(cur)|set(old) if cur.get(f)!=old.get(f)))
    # The first snapshot had a shell error after these fields. It supplies no admission.
    excerpt=exact(L/'orderhigh_admit139.out','14cf260c9fca53d53460f8eb3ad5b0a8dcdc5b68317157ea6c3a482f6fc5f527').decode().splitlines()
    exact(L/'orderhigh_admit139.err','c00ad29ee190f2ab3c4cc790039977f3ca0eca743649ce50754221dca8cecf27')
    check(json.loads(exact(L/'orderhigh_admit139.status','df3895393000a52ee462e7446adbe5602af9b98d5a6a1c615ad23ec2eeff654f'))[-1]==1,'preserve administrative error')
    check(len([x for x in excerpt if x.startswith('sample ')])==4,'samples')
    lo=int([x for x in excerpt if x.startswith('sample ')][-1].split()[1])
    check(lo==1797784341835774059,'139 observation')
    r=json.loads(exact(P.parent/'decision08p/resource.json','27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d'))
    schedule=r['schedule']
    check(r['run']=='MT139-CL1311-08-a01' and schedule['mode']=='shared' and
          schedule['peak_mib']+schedule['margin_mib']==24576 and schedule['host_bytes']==24*2**30,'original 08')
    hi=1798473540000000000
    check(schedule['from_ns']<=lo<=time.time_ns()<hi<schedule['expires_ns'],'time')
    return dict(seed='07_then_08',package=package,verdict='PASS',from_ns=lo,until_ns=hi,k6_active=False,
                other_ram_bytes=0,other_gpu_mib=0,c_live_until_ns=1797811200000000000)
if __name__=='__main__':
    ticket=bind(*sys.argv[1:])
    raw=(json.dumps(ticket,sort_keys=True,separators=(',',':'))+'\n').encode()
    out=P/'grant139.json'
    with out.open('xb') as f:
        check(f.write(raw)==len(raw),'write')
        f.flush()
        os.fsync(f.fileno())
    print(exact(out,H(raw)).decode().strip())
    print('sha256',H(raw))
