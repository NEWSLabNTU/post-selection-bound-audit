"""B3 alternative. No model, launch, I/O roots or transfer service. Requires prior seal.
Independent enumeration of dense_b physical actions. R9 emission separately authorized."""
import json, hashlib, struct, math
from collections import Counter
def check(ok):
    if not ok:raise ValueError("rejected ledger")
def actions(r):
    ids=tuple(r['roster'])
    yield ('S0',ids,None,None)
    for kind in ('D','R','O'):
        for j,t in enumerate(ids[1:],1):
            remaining=tuple(x for ix,x in enumerate(ids) if ix!=j)
            if kind=='D': yield ('D:'+str(j),remaining,t,None)
            elif kind=='R':
                for i,b in enumerate(r['outside']):
                    yield (f'R:{j}:{i}',remaining+(b,),t,b)
            else: yield ('O:'+str(j),remaining+(t,),t,t)
def inspect(site,seed,receiver=None):
    check(seed in (20261006,20261007,20261008))
    m=site.independent_manifest(seed)
    check(m.signed and m.seed==seed and site.validate_whole_roots(m) is True)
    if receiver is not None:check(site.separate_r9_authority(m,receiver) is True)
    seen=set();tot=Counter();k=0;full=hashlib.sha256();r9=hashlib.sha256()
    for i,r in enumerate(site.registered_windows_in_source_order(m)):
        check(r['window_id'] not in seen);seen.add(r['window_id'])
        unit=m.window(i)
        check(m.checkpoint==site.independent_expected_weight(seed))
        check(unit.start==k and site.verify_assignment(unit,i,seed) is True)
        local=hashlib.sha256();keys=hashlib.sha256();short=hashlib.sha256()
        with site.locked_source(unit) as source:
            for key,ids,outgoing,incoming in actions(r):
                z=source.read(5845)
                check(len(z)==5845)
                pos,top=struct.unpack_from('<IB',z)
                check(pos==k and top<6)
                paths=struct.unpack_from('<720d',z,5)
                score=struct.unpack_from('<6d',z,5765)
                check(all(map(math.isfinite,paths)) and all(map(math.isfinite,score)))
                check(min(score)>=0 and abs(math.fsum(score)-1)<=1e-6 and score.index(max(score))==top)
                physical=['DenseTNT',seed,m.checkpoint,r['window_id'],r['scenario_id'],r['sdc_id'],20,
                          r['pose'],key,list(ids),outgoing,incoming]
                b=json.dumps(physical,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode('utf8')
                keyhash=hashlib.sha256(b).digest()
                check(z[-32:]==keyhash)
                keys.update(keyhash);full.update(z);local.update(z)
                # 60 frames*16 bytes = 960 per mode. The first 480 B of EACH mode are needed.
                part=z[:5]+b''.join(z[5+960*j:485+960*j] for j in range(6))+z[5765:5813]
                check(len(part)==2933)
                short.update(part);r9.update(part)
                if receiver is not None:check(receiver.write(part)==2933)
                tot[key.split(':')[0]]+=1;k+=1
            check(source.read(1)==b'' and k==unit.start+unit.count and local.hexdigest()==unit.digest)
        check(site.validate_independent_window(unit,keys.hexdigest(),short.hexdigest()) is True)
    check(len(seen)==5858 and k==3299254 and tot=={'S0':5858,'D':148468,'R':2996460,'O':148468})
    check(site.confirm_global(m,full.hexdigest(),r9.hexdigest()) is True)
    if receiver is not None:
        check(receiver.close_and_reconcile(k*2933,r9.hexdigest()) is True)
    return True
