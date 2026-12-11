"""Continue the protected transfer with one read and at most one receiver call in flight."""
import base64
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import zlib

import relay_ledgers as relay
from s06_boundary import old, recorded, session

relay.records = session
remote_batch = '/home/thsxw/cl812_s06_rehearsal_01/s06_batches_02'


def read(p):
    return json.loads(p.read_bytes())


def remaining_parts(parts, receiver):
    result=[]
    for role,name,offset,length,size,mtime in parts:
        skip = min(length,max(0,receiver.get(role+'/'+name,[0])[0]-offset))
        if length>skip:
            result.append((role,name,offset+skip,length-skip,size,mtime))
    return result


def send(n, token, checksum, size):
    cmd=f"""from pathlib import Path
import base64,zlib,hashlib,os
p=Path({remote_batch!r})/'batch_{n:05d}.bin'
t={token!r}.replace('_s','/').replace('_p','+')
b=zlib.decompress(base64.b64decode(t+'='*(-len(t)%4),validate=True))
assert len(b)=={size} and hashlib.sha256(b).hexdigest()=={checksum!r}
with p.open('xb') as f:
    f.write(b)
    f.flush()
    os.fsync(f.fileno())
print('STORED',{n},len(b),hashlib.sha256(b).hexdigest())
"""
    reply=relay.write_remote(cmd,n).decode().strip()
    assert reply==f'STORED {n} {size} {checksum}',reply


def finish_role(role, mapping, hashes, receiver):
    request={'role':role,'pieces':mapping,'want':hashes,'prefix':receiver}
    data=zlib.compress(json.dumps(request,separators=(',',':')).encode(),6)
    token=base64.b64encode(data).decode().replace('/','_s').replace('+','_p').rstrip('=')
    code=(relay.task/'exec/s06_publish_role.py').read_text(encoding='utf-8')
    call='TOKEN='+repr(token)+'\n'+code
    m=relay.write_remote(call,21000+['pair_formal','pair_certificate','formal','partial'].index(role))
    print(m.decode(),flush=True)
    relay.save('accepted_'+role+'.json',{'source':hashes,'response':m.decode()})


def main():
    boundary=read(session/'boundary_pass.json')
    receiver=read(session/'receiver.json')
    inv=read(old/'inventory.json')
    state=read(session/'verified_prefix_guard.json')
    baseline=read(old/'baseline.json')
    assert state['baseline']==baseline['baseline'] and state['peak']<baseline['threshold']
    fresh=json.loads(relay.unpack_field(relay.source({'op':'inventory'},10),b'INVENTORY'))
    assert fresh==inv,'source inventory changed before continuation'
    relay.write_remote(f"from pathlib import Path\np=Path({remote_batch!r})\np.mkdir(mode=0o700)\n(p/'interrupted').mkdir()\n(p/'assembly').mkdir()",10)
    groups=list(relay.chunks(inv))
    sizes={r['role']+'/'+r['name']:r['size'] for r in inv}
    hashes={k:v[1] for k,v in receiver.items() if v[0]==sizes[k]}
    fragment={k for k,v in receiver.items() if v[0]<sizes[k]}
    partial_hashes={k:hashlib.sha256() for k in fragment}
    for n,parts in enumerate(groups,2):
        if n>65:break
        if not any(r+'/'+name in fragment for r,name,*_ in parts):continue
        b=zlib.decompress(base64.b64decode(relay.unpack_field(recorded(n,'142'),b'DATA'),validate=True))
        pos=0
        for r,name,off,length,_,_ in parts:
            key=r+'/'+name
            if key in fragment and off<receiver[key][0]:
                lim=min(length,receiver[key][0]-off)
                partial_hashes[key].update(b[pos:pos+lim])
            pos+=length
    assert all(h.hexdigest()==receiver[k][1] for k,h in partial_hashes.items())
    for role in ['pair_formal','pair_certificate']:
        finish_role(role,{}, {k:v for k,v in hashes.items() if k.startswith(role+'/')},receiver)
    total=boundary['bytes']
    mapping={}
    pending=None
    prior_role=None
    def finish(role):
        selected={k:v for k,v in hashes.items() if k.startswith(role+'/')}
        assert set(selected)=={k for k in sizes if k.startswith(role+'/')}
        finish_role(role,mapping,selected,receiver)
        mapping.clear()
    with ThreadPoolExecutor(max_workers=1) as pool:
        for n,parts in enumerate(groups,2):
            parts=remaining_parts(parts,receiver)
            if not parts:continue
            role=parts[0][0]
            if prior_role and role!=prior_role:
                pending.result()
                pending=None
                finish(prior_role)
            prior_role=role
            response=relay.source(dict(op='read',previous=state,pieces=parts),n)
            state=json.loads(relay.unpack_field(response,b'GUARD'))
            relay.save(f'guard_{n:05d}.json',state)
            packed=relay.unpack_field(response,b'DATA')
            b=zlib.decompress(base64.b64decode(packed,validate=True))
            assert len(b)==sum(r[3] for r in parts)
            pos=0
            for r,name,off,length,size,_ in parts:
                key=r+'/'+name
                if off==0:partial_hashes[key]=hashlib.sha256()
                h=partial_hashes[key]
                h.update(memoryview(b)[pos:pos+length])
                mapping.setdefault(key,[]).append((n,pos,off,length))
                if off+length==size:
                    hashes[key]=h.hexdigest()
                    del partial_hashes[key]
                pos+=length
            if pending:pending.result()
            token=packed.decode().replace('/','_s').replace('+','_p').rstrip('=')
            checksum=hashlib.sha256(b).hexdigest()
            pending=pool.submit(send,n,token,checksum,len(b))
            total+=len(b)
            relay.save(f'source_{n:05d}.json',dict(parts=parts,sha256=checksum,size=len(b),total=total))
            print('SOURCE',n,role,total,'peak',state['peak'],'stop',state['threshold'],flush=True)
        pending.result()
    state=json.loads(relay.unpack_field(relay.source(dict(op='end',previous=state),19000),b'GUARD'))
    relay.save('end.json',state)
    finish(prior_role)
    assert set(hashes)==set(sizes) and total==sum(sizes.values())
    relay.save('source_sha256.json',hashes)
    # Each role has been rehashed from closed files at its final location. Combine the four receipts.
    cmd=f"""from pathlib import Path
import json,hashlib
b=Path({remote_batch!r})
d=Path({relay.destination!r})
m={{}}
for role in ['pair_formal','pair_certificate','formal','partial']:
    m.update(json.loads((b/(role+'.verified.json')).read_bytes()))
payload=json.dumps(m,sort_keys=True).encode()
assert hashlib.sha256(payload).hexdigest()=={hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()!r}
with (d/'verified.json').open('xb') as f:f.write(payload)
print('VERIFIED',len(m),{total},hashlib.sha256(payload).hexdigest())
"""
    print(relay.write_remote(cmd,25000).decode(),flush=True)


if __name__=='__main__':
    main()
