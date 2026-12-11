"""Compare the frozen inventory, each retained source batch and the live receiver's bytes, before continuing."""
import base64
import hashlib
import json
import sys
import zlib
from pathlib import Path
import relay_ledgers as relay

old = relay.task/'records/S04_TRANSFER_01'
session = relay.task/'records/S06_TRANSFER_02'
relay.records = session
sha = hashlib.sha256


def recorded(n, host):
    m = json.loads((old/f'{n:05d}_{host}.json').read_bytes())
    addr, path, logs = relay.wrappers[host]
    directory = (relay.root/path).parent/logs/f"{m['n']:04d}_{addr}"
    b = (directory/'stdout.txt').read_bytes()
    assert json.loads((directory/'meta.json').read_bytes()) == m and m['rc']==0
    assert sha(b).hexdigest()==m['stdout_sha256']
    return b


def run():
    session.mkdir()
    inv = json.loads((old/'inventory.json').read_bytes())
    comparison = relay.write_remote("""from pathlib import Path
import json,hashlib
p=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers')
result={}
for role in ['pair_formal','pair_certificate','formal','partial']:
    for file in sorted((p/role).iterdir()):
        assert file.resolve()==file and file.is_file()
        h=hashlib.sha256()
        with file.open('rb') as f:
            for b in iter(lambda:f.read(2**20),b''): h.update(b)
        result[role+'/'+file.name]=[file.stat().st_size,h.hexdigest()]
print('BOUNDARY',json.dumps(result,sort_keys=True))
""",0)
    receiver = json.loads(relay.unpack_field(comparison,b'BOUNDARY'))
    relay.save('receiver.json',receiver)
    sizes={r['role']+'/'+r['name']:r['size'] for r in inv}
    offset_bytes, matched, seen65 = 0, {}, 0
    for n,parts in enumerate(relay.chunks(inv),2):
        if n>65:break
        response=recorded(n,'142')
        data=zlib.decompress(base64.b64decode(relay.unpack_field(response,b'DATA'),validate=True))
        assert len(data)==sum(row[3] for row in parts)
        if n<65:
            observed=recorded(n,'241').decode().strip()
            assert observed==f'RECEIVED {len(data)} {sha(data).hexdigest()}'
        pos=0
        for role,name,off,length,_,_ in parts:
            key=role+'/'+name
            stop=receiver.get(key,[0])[0]
            available=max(0,min(stop-off,length))
            if n<65:assert available==length,(n,key,off,length,stop)
            if available:
                if off==0:matched[key]=[0,sha()]
                acc=matched[key]
                assert acc[0]==off
                acc[1].update(data[pos:pos+available])
                acc[0]+=available
            if n==65:seen65+=available
            pos+=length
        if n<65:offset_bytes+=len(data)
    assert set(matched)==set(receiver), 'unexpected recipient files'
    for key,(length,h) in matched.items():
        assert [length,h.hexdigest()]==receiver[key] and length<=sizes[key],key
    assert sum(v[0] for v in receiver.values())==offset_bytes+seen65
    guard=json.loads(relay.unpack_field(response,b'GUARD'))
    relay.save('interrupted_guard.json',guard)
    relay.save('local_prefix.json',dict(last_confirmed=64,confirmed_bytes=offset_bytes,
          batch_65_bytes=seen65,prefixes=len(matched),fragment=[k for k,v in receiver.items() if v[0]<sizes[k]]))
    print('COMPARE PC receipts to 241',len(matched),'files',offset_bytes,'confirmed +',seen65,'batch 65 bytes',flush=True)
    # Compare the original ledger file stats and bytes again at the read-only source.
    sourcebase=(relay.task/'exec/guarded_source.py').read_text(encoding='utf-8').split("if JOB['op'] == 'inventory':")[0]
    code=(relay.task/'exec/s06_source_prefix.py').read_text(encoding='utf-8')
    reduced=[(r['role'],r['name'],r['size'],r['mtime_ns'],*receiver[r['role']+'/'+r['name']])
             for r in inv if r['role']+'/'+r['name'] in receiver]
    script="set -eu\n/usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -ISB - <<'CL812'\n"
    r=relay.call('142',script+sourcebase+'\nPREVIOUS='+repr(guard)+'\nROWS='+repr(reduced)+'\n'+code+"\nCL812\n",0)
    new_guard=json.loads(relay.unpack_field(r,b'GUARD'))
    relay.save('verified_prefix_guard.json',new_guard)
    relay.save('boundary_pass.json',dict(files=len(receiver),bytes=offset_bytes+seen65,sha256=sha(comparison).hexdigest()))
    print('COMPARE live source to receiver',r.decode().splitlines()[0], 'peak',new_guard['peak'],flush=True)

if __name__=='__main__':
    run()
