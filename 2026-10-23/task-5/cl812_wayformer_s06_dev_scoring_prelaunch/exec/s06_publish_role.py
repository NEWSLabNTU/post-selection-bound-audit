"""Assemble one role from immutable numbered batches and rehash every final file on 241."""
import base64
import ctypes
import hashlib
import json
import os
from pathlib import Path
import shutil
import zlib

token=TOKEN.replace('_s','/').replace('_p','+')
request=json.loads(zlib.decompress(base64.b64decode(token+'='*(-len(token)%4),validate=True)))
role=request['role']
dest=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers')
batch=dest.parent/'s06_batches_02'
pieces=request['pieces']
prefix=request['prefix']
want=request['want']

def file_sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(2**20),b''):h.update(block)
    return h.hexdigest()

def preserve_original(p,q):
    # Linux RENAME_NOREPLACE keeps the original inode and forbids overwriting an archive record.
    libc=ctypes.CDLL(None,use_errno=True)
    if libc.renameat2(-100,os.fsencode(p),-100,os.fsencode(q),1)!=0:
        err=ctypes.get_errno()
        raise OSError(err,os.strerror(err))

for key,expected in want.items():
    p=dest/key
    assert p.parent==dest/role and p.resolve()==p
    if key in pieces:
        stage=batch/'assembly'/(role+'_'+p.name)
        with stage.open('xb') as f:
            if key in prefix:
                assert file_sha(p)==prefix[key][1] and p.stat().st_size==prefix[key][0]
                with p.open('rb') as original:shutil.copyfileobj(original,f)
            for n,pos,offset,length in pieces[key]:
                assert f.tell()==offset
                with (batch/f'batch_{n:05d}.bin').open('rb') as chunk:
                    chunk.seek(pos)
                    data=chunk.read(length)
                assert len(data)==length
                f.write(data)
            f.flush()
            os.fsync(f.fileno())
        assert file_sha(stage)==expected,(key,'assembly',file_sha(stage),expected)
        if key in prefix:
            preserve_original(p,batch/'interrupted'/(role+'_'+p.name))
        os.link(stage,p)
    observed=file_sha(p)
    assert observed==expected,(key,'receiver',observed,expected)
assert {role+'/'+p.name for p in (dest/role).iterdir()}==set(want)
with (batch/(role+'.verified.json')).open('x') as f:json.dump(want,f,sort_keys=True)
print('ROLE_VERIFIED',role,len(want),sum((dest/key).stat().st_size for key in want))
