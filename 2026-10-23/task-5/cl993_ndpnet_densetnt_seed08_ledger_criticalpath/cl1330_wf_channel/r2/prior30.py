"""Encrypted administrative prefix for one return. No authority comes from the wire.
The original issuers authenticate the three raw pins before releasing this pair.
They also verify the originating successful exit and absence of outstanding faults.
"""
import json
import os
import stat
import struct
import split
from relay30 import BLOCK, need, sha, token, wire

FIELDS=('permit','access','done')
SIZE=struct.Struct('>III')


def pack(parts):
    need(len(parts)==3 and all(type(x) is bytes and x for x in parts))
    need(sum(map(len,parts))+SIZE.size+64<=BLOCK)
    return SIZE.pack(*map(len,parts))+b''.join(parts)


def unpack(body):
    need(SIZE.size<len(body)<=BLOCK-64)
    a,b,c=SIZE.unpack_from(body)
    i=SIZE.size
    need(min(a,b,c)>0 and a+b+c+i==len(body))
    return body[i:i+a],body[i+a:i+a+b],body[i+a+b:]


def decode(raw):
    def unique(pairs):
        need(len(pairs)==len(dict(pairs)))
        return dict(pairs)
    obj=json.loads(raw.decode('utf-8'),object_pairs_hook=unique)
    need(type(obj) is dict and wire(obj))
    return obj


def verify(a,stage,pins,parts):
    need(stage in split.PHASES[3:6] and set(pins)==set(FIELDS))
    pack(parts)
    need(all(sha(v)==token(pins[k]) for k,v in zip(FIELDS,parts)))
    need(len(set(pins.values()))==3 and a['prior'][stage]==pins['done'])
    old,access,done=map(decode,parts)
    inv=token(a['inventory_sha256'])
    item=token(a['item13_sha256'])
    prev=split.PHASES[:split.PHASES.index(stage)]
    need(set(a['prior'])==set(prev+(stage,)))
    need(old['scope']==a['scope']=='Wayformer-nuPlan-7b' and old['phase']==stage)
    need(type(old['attempt']) is int and old['attempt']==1 and old['truth_join'] is False)
    need(old['owner'] and old['signed_at'] and old['inventory_sha256']==inv and old['item13_sha256']==item)
    need(old['prior']=={k:token(a['prior'][k]) for k in prev})
    need(old['accepted_comparison']==token(a['accepted_comparison']))
    need(access==dict(phase=stage,inventory=inv,permit=pins['permit']))
    remote=done['private']
    need(done==dict(phase=stage,status='PASS',inventory=inv,item13=item,permit=pins['permit'],private=remote))
    need(type(remote['seed']) is int and remote['seed']==int(stage[1:]))
    need(set(remote)==set('seed gpu model cache_sha256 common windows actions index header completion controls'.split()))
    return remote


def paths(root,stage):
    need(stage in split.PHASES[3:6])
    for directory in (root,root/'authority'):
        st=directory.lstat()
        need(directory.resolve(strict=True)==directory and stat.S_ISDIR(st.st_mode))
        need(st.st_uid==os.geteuid() and st.st_mode&0o077==0)
    need(not any(os.path.lexists(root/(stage+k)) for k in ('.stop','.stop.json')))
    return root/'authority'/(stage+'.json'),root/(stage+'.access.json'),root/(stage+'.done.json')


def read(path):
    with os.fdopen(os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.geteuid())
        need(0<st.st_size<=BLOCK)
        raw=f.read(BLOCK+1)
        need(len(raw)==st.st_size and os.path.samestat(st,path.lstat()))
        return raw


def send(ctx,stage,pins,prior,ch):
    need(ctx.permit['phase']=='send_'+stage and ch.spec['stage']==stage)
    originals=tuple(read(p) for p in paths(ctx.root,stage))
    need(wire(verify(ctx.permit,stage,pins,originals))==wire(prior[stage]))
    ch.send_prior(*originals)


def receive(ctx,stage,pins,names,check_chain,ch):
    need(ctx.permit['phase']=='receive_'+stage and ch.spec['stage']==stage)
    need(tuple(names)==split.PHASES[:split.PHASES.index(stage)+1])
    out=paths(ctx.root,stage)
    need(not any(os.path.lexists(p) for p in (*out,ctx.root/stage,
             *(ctx.root/(stage+s) for s in ('.intent','.ack','.controls.json')))))
    def install(parts):
        remote=verify(ctx.permit,stage,pins,parts)
        for p,raw in zip(out,parts):
            with os.fdopen(os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600),'wb') as f:
                need(f.write(raw)==len(raw))
                f.flush()
                os.fsync(f.fileno())
            fd=os.open(p.parent,os.O_DIRECTORY|os.O_NOFOLLOW)
            try:os.fsync(fd)
            finally:os.close(fd)
            need(read(p)==raw)
        prior=check_chain(ctx,names)
        need(wire(prior[stage])==wire(remote))
        need(ctx.permit['accepted_comparison']==prior['compare']['comparison']['sha256'])
        return prior
    return ch.receive_prior(install)
