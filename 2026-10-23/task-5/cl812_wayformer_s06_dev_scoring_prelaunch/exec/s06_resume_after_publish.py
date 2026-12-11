"""Recover the timed-out response by checking completed receipts; transfer only the remaining role."""
import ast
import base64
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zlib
import relay_ledgers as relay
import s06_resume_relay as previous

read=previous.read
old=previous.old
second=previous.session
third=relay.task/'records/S06_TRANSFER_03'
old_batches=previous.remote_batch
new_batches='/home/thsxw/cl812_s06_rehearsal_01/s06_batches_03'


def remote_long(code,seq):
    addr,path,logs=relay.wrappers['241']
    script="set -eu\n/usr/bin/python3 -ISB - <<'CL812'\n"+code+"\nCL812\n"
    shell=third/f'command_{seq:05d}_241.sh'
    with shell.open('xb') as f:f.write(script.encode())
    wrapper=relay.root/path
    p=subprocess.run([sys.executable,str(wrapper),addr,'--script',str(shell),'--timeout','5400'],
                     capture_output=True)
    match=re.search(rb'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)',p.stdout[-300:])
    if not match:raise RuntimeError('wrapper did not return receipt: '+p.stderr[-1500:].decode(errors='replace'))
    folder=wrapper.parent/logs/f'{int(match[1]):04d}_{addr}'
    meta=read(folder/'meta.json')
    out=(folder/'stdout.txt').read_bytes()
    assert meta['request_sha256']==hashlib.sha256(script.encode()).hexdigest()
    assert meta['stdout_sha256']==hashlib.sha256(out).hexdigest()
    relay.save(f'{seq:05d}_241.json',meta)
    if p.returncode or meta['rc']!=0:raise RuntimeError(f"241 rc={meta['rc']} "+p.stderr[-1500:].decode(errors='replace'))
    return out.decode()


def unpack(token):
    s=token.replace('_s','/').replace('_p','+')
    return json.loads(zlib.decompress(base64.b64decode(s+'='*(-len(s)%4),validate=True)))


def pack(obj):
    return base64.b64encode(zlib.compress(json.dumps(obj,separators=(',',':')).encode())).decode().replace('/','_s').replace('+','_p').rstrip('=')


def check_formal():
    m=read(second/'21002_241.json')
    assert m['rc']=='timeout'
    log=relay.root/'cl131_post_seed2_tools/phase_b/ssh_log'
    original=(log/f"{m['n']:04d}_{m['host']}"/'request.txt').read_text(encoding='utf-8')
    assert hashlib.sha256(original.encode()).hexdigest()==m['request_sha256']
    bound=unpack(ast.literal_eval(next(line[6:] for line in original.splitlines() if line.startswith('TOKEN='))))
    assert bound['role']=='formal'
    hashes=bound['want']
    end=read(second/'source_00778.json')
    assert end['total']==19513812045
    for n in range(66,779):
        item=read(second/f'source_{n:05d}.json')
        for host in ('142','241'):
            meta=read(second/f'{n:05d}_{host}.json')
            addr,wrapper,logs=relay.wrappers[host]
            folder=(relay.root/wrapper).parent/logs/f"{meta['n']:04d}_{addr}"
            assert read(folder/'meta.json')==meta and meta['rc']==0
            if host=='241':
                value=(folder/'stdout.txt').read_bytes()
                assert hashlib.sha256(value).hexdigest()==meta['stdout_sha256']
                assert value.decode().strip()==f"STORED {n} {item['size']} {item['sha256']}"
    want=hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest()
    # The first command continued after SSH timeout. Its receipt exists only after every closed file was hashed.
    text=remote_long(f"""from pathlib import Path
import hashlib,json,time
p=Path({old_batches!r})/'formal.verified.json'
for _ in range(120):
    if p.is_file() and p.stat().st_size=={len(json.dumps(hashes,sort_keys=True).encode())}:break
    time.sleep(10)
b=p.read_bytes()
h=hashlib.sha256(b).hexdigest()
assert h=={want!r},(h,{want!r})
m=json.loads(b)
root=Path({relay.destination!r})
assert set(m)=={{'formal/'+f.name for f in (root/'formal').iterdir()}}
assert set((root/'partial').iterdir())==set()
print('FORMAL_CONFIRMED',len(m),sum((root/k).stat().st_size for k in m),h,m['formal/INDEX.json'])
""",1)
    print(text.strip(),flush=True)
    relay.save('accepted_formal.json',dict(source=hashes,response=text,bound_request_sha=m['request_sha256']))
    return hashes


def main():
    third.mkdir()
    relay.records=third
    formal=check_formal()
    inv=read(old/'inventory.json')
    assert json.loads(relay.unpack_field(relay.source(dict(op='inventory'),2),b'INVENTORY'))==inv
    state=read(second/'guard_00778.json')
    previous.remote_batch=new_batches
    relay.write_remote(f"from pathlib import Path\np=Path({new_batches!r})\np.mkdir(mode=0o700)\n(p/'assembly').mkdir()\n(p/'interrupted').mkdir()",2)
    mapping,hashes,active={},{},{}
    total=read(second/'source_00778.json')['total']
    pending=None
    with ThreadPoolExecutor(max_workers=1) as pool:
        for n,parts in enumerate(relay.chunks(inv),2):
            if n<=778:continue
            assert all(p[0]=='partial' for p in parts)
            response=relay.source(dict(op='read',previous=state,pieces=parts),n)
            state=json.loads(relay.unpack_field(response,b'GUARD'))
            relay.save(f'guard_{n:05d}.json',state)
            packed=relay.unpack_field(response,b'DATA')
            b=zlib.decompress(base64.b64decode(packed,validate=True))
            assert len(b)==sum(p[3] for p in parts)
            pos=0
            for r,name,off,length,size,_ in parts:
                k=r+'/'+name
                if off==0:active[k]=hashlib.sha256()
                active[k].update(memoryview(b)[pos:pos+length])
                mapping.setdefault(k,[]).append((n,pos,off,length))
                if off+length==size:hashes[k]=active.pop(k).hexdigest()
                pos+=length
            if pending:pending.result()
            h=hashlib.sha256(b).hexdigest()
            t=packed.decode().replace('/','_s').replace('+','_p').rstrip('=')
            pending=pool.submit(previous.send,n,t,h,len(b))
            total+=len(b)
            relay.save(f'source_{n:05d}.json',dict(parts=parts,sha256=h,size=len(b),total=total))
            print('SOURCE',n,'partial',total,'peak',state['peak'],'stop',state['threshold'],flush=True)
        pending.result()
    state=json.loads(relay.unpack_field(relay.source(dict(op='end',previous=state),19000),b'GUARD'))
    relay.save('end.json',state)
    assert not active and total==sum(r['size'] for r in inv)
    code=(relay.task/'exec/s06_publish_role.py').read_text(encoding='utf-8')
    assert code.count("'s06_batches_02'")==1
    code=code.replace("'s06_batches_02'","'s06_batches_03'")
    out=remote_long('TOKEN='+repr(pack(dict(role='partial',pieces=mapping,want=hashes,prefix={})))+'\n'+code,21003)
    print(out.strip(),flush=True)
    relay.save('accepted_partial.json',dict(source=hashes,response=out))
    whole=dict(formal)
    whole.update(hashes)
    for role in ('pair_formal','pair_certificate'):whole.update(read(second/('accepted_'+role+'.json'))['source'])
    assert set(whole)=={r['role']+'/'+r['name'] for r in inv}
    sha=hashlib.sha256(json.dumps(whole,sort_keys=True).encode()).hexdigest()
    relay.save('source_sha256.json',whole)
    print(remote_long(f"""from pathlib import Path
import hashlib,json
d=Path({relay.destination!r})
m={{}}
for role in ['pair_formal','pair_certificate','formal','partial']:
    p=Path({new_batches!r} if role=='partial' else {old_batches!r})
    m.update(json.loads((p/(role+'.verified.json')).read_bytes()))
b=json.dumps(m,sort_keys=True).encode()
h=hashlib.sha256(b).hexdigest()
assert h=={sha!r}
with (d/'verified.json').open('xb') as f:f.write(b)
print('VERIFIED',len(m),{total},h)
""",25000),flush=True)

if __name__=='__main__':main()
