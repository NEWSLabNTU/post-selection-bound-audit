"""Foreground PC relay through the two bound SSH wrappers; stops on any failed receipt."""
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zlib

task = Path(__file__).resolve().parents[1]
root = task.parent
records = task/'records'/'S04_TRANSFER_01'
destination = '/home/thsxw/cl812_s06_rehearsal_01/ledgers'
wrappers = {
    '142': ('10.2.15.142', 'cl471_wayformer_training/remote/ssh142.py', 'ssh142_log'),
    '241': ('10.4.42.241', 'cl131_post_seed2_tools/phase_b/ssh_log.py', 'ssh_log'),
}


def save(name, obj):
    with (records/name).open('x', encoding='utf-8') as out:
        json.dump(obj, out, sort_keys=True)


def call(key, script, seq):
    host, wrapper, log = wrappers[key]
    p = root/wrapper
    with tempfile.NamedTemporaryFile(mode='wb', delete=False, dir=records, suffix='.sh') as f:
        f.write(script.encode())
        path = Path(f.name)
    # Large request bytes are already retained by the wrapper, stdout contains its final receipt number.
    with tempfile.TemporaryFile() as out:
        proc = subprocess.run([sys.executable, str(p), host, '--script', str(path), '--timeout', '420'],
                              stdout=out, stderr=subprocess.PIPE)
        size = out.tell()
        out.seek(max(0,size-2000))
        tail = out.read().decode(errors='replace')
        m = re.search(r'\[ssh_log\] #(\d+) host=\S+ rc=(\S+)', tail)
        if not m:
            raise RuntimeError(f'{key} {seq} wrapper refused or failed: {tail[-600:]} {proc.stderr[-300:]!r}')
    folder = p.parent/log/(f'{int(m[1]):04d}_'+host)
    meta = json.loads((folder/'meta.json').read_bytes())
    assert meta['request_sha256'] == hashlib.sha256(script.encode()).hexdigest()
    result = (folder/'stdout.txt').read_bytes()
    assert hashlib.sha256(result).hexdigest() == meta['stdout_sha256']
    save(f'{seq:05d}_{key}.json', meta)
    if proc.returncode or meta['rc'] != 0:
        raise RuntimeError(f'{key} {seq} stopped: {result[-1200:].decode(errors="replace")} {proc.stderr[-500:]!r}')
    # Remove just our named temporary duplicate after the wrapper has committed the exact request.
    path.unlink()
    return result


def source(job, n):
    code = (task/'exec/guarded_source.py').read_text(encoding='utf-8')
    return call('142', "set -eu\n/usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -ISB - <<'CL812'\nJOB = "
                +repr(job)+"\n"+code+"\nCL812\n", n)


def write_remote(script, n):
    return call('241', "set -eu\n/usr/bin/python3 -ISB - <<'CL812'\n"+script+"\nCL812\n", n)


def unpack_field(data, name):
    return next(row.split(b' ', 1)[1] for row in data.splitlines() if row.startswith(name+b' '))


def chunks(inventory):
    work, total, role = [], 0, None
    for item in inventory:
        if role != item['role'] and work:
            yield work
            work, total = [], 0
        role = item['role']
        offset = 0
        while offset < item['size']:
            length = min(24 * 1024**2-total, item['size']-offset)
            work.append((role,item['name'],offset,length,item['size'],item['mtime_ns']))
            offset += length
            total += length
            if total == 24 * 1024**2:
                yield work
                work, total = [], 0
    if work:
        yield work


def main():
    records.mkdir()
    inv = json.loads(unpack_field(source(dict(op='inventory'),0), b'INVENTORY'))
    save('inventory.json', inv)
    dirs = sorted({row['role'] for row in inv})
    assert dirs == ['formal','pair_certificate','pair_formal','partial']
    write_remote(f"from pathlib import Path\np=Path({destination!r})\np.mkdir()\nfor name in {dirs!r}: (p/name).mkdir()", 0)
    state = json.loads(unpack_field(source(dict(op='baseline'),1), b'GUARD'))
    save('baseline.json', state)
    print('BASELINE',state['baseline'],'stop',state['threshold'],flush=True)
    hashes, current, all_bytes = {}, None, 0
    for seq, pieces in enumerate(chunks(inv),2):
        data = source(dict(op='read', previous=state, pieces=pieces),seq)
        state = json.loads(unpack_field(data,b'GUARD'))
        packed = unpack_field(data,b'DATA')
        plain = zlib.decompress(base64.b64decode(packed))
        assert len(plain) == sum(x[3] for x in pieces)
        checksum = hashlib.sha256(plain).hexdigest()
        token = packed.decode().replace('/','_s').replace('+','_p').rstrip('=')
        script = f"""from pathlib import Path
import base64, zlib, hashlib, os
p=Path({destination!r})
t={token!r}.replace('_s','/').replace('_p','+')
b=zlib.decompress(base64.b64decode(t+'='*(-len(t)%4),validate=True))
assert hashlib.sha256(b).hexdigest()=={checksum!r}
i=0
for role,name,offset,length,size,mtime in {pieces!r}:
    file=p/role/name
    assert file.resolve()==file and file.parent.parent==p
    with file.open('xb' if offset==0 else 'r+b') as f:
        assert f.seek(0,2)==offset
        f.write(b[i:i+length])
        f.flush()
        os.fsync(f.fileno())
    i+=length
assert i==len(b)
print('RECEIVED',i,{checksum!r})
"""
        write_remote(script,seq)
        i = 0
        for role, name, offset, length, size, _ in pieces:
            if offset == 0:
                current = hashlib.sha256()
            current.update(memoryview(plain)[i:i+length])
            i += length
            if offset+length == size:
                hashes[role+'/'+name] = current.hexdigest()
        all_bytes += len(plain)
        save(f'guard_{seq:05d}.json',state)
        print('TRANSFER',seq,role,all_bytes,'peak',state['peak'],'threshold',state['threshold'],flush=True)
    state = json.loads(unpack_field(source(dict(op='end',previous=state),seq+1),b'GUARD'))
    save('end.json',state)
    save('source_sha256.json',hashes)
    script = f"""import hashlib,json
from pathlib import Path
p=Path({destination!r})
checks={hashes!r}
for rel,want in checks.items():
    h=hashlib.sha256()
    with (p/rel).open('rb') as f:
        for b in iter(lambda:f.read(2**20),b''): h.update(b)
    assert h.hexdigest()==want,rel
with (p/'verified.json').open('x') as f: json.dump(checks,f,sort_keys=True)
print('VERIFIED',len(checks),{all_bytes})
"""
    print(write_remote(script,seq+1).decode(),flush=True)


if __name__ == '__main__':
    main()
