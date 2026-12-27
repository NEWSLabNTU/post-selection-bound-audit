"""WF nuPlan 7b, first observation of the fixed own_base references on 241.
No CLI, path parameter, search, permit issuer, output writer or model evaluation.
The external custodian verifies the actual signed permit, exact loaded program,
original root provenance and independent first-use registry BEFORE file access.
The verifier must obtain the lock and receipt digests through an authenticated
independent channel. A digest supplied by the observer alone is not evidence.
"""
import hashlib
import json
import math
import os
import re
import socket
import stat
import struct
import sys
import time
from contextlib import ExitStack

ROOT = '/home/thsxw/cl788/wayformer_nuplan_policy31_formal_20261211_a01/fits/own_base'
HOST = 'newslab-server-241'
PINS = dict(
    scope='88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031',
    index='383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4',
    timing='2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51',
    catalog='c5f56c9bc4e241d1d71f334624e3a61cdcb2a13b63b1678bd470c786e90f4fb4',
    ref22='117a6251a962ccf81341bff15a88263b7d0548bed60170baa91c6cf860bd7fb3',
    consumer='c096496ea7b07fb4054546d61a754b8ebf2cd5ffb76be6fe2e8ab5550e869411')
ANCHORS = {
    'selection/G_direct_s20261006.json':'fac576d9e2bc97e7843b99466c21812ba39e7df91c9d47c2867284cb997451c5',
    'selection/G_direct_s20261007.json':'aee7ca8f41474ba9b3fd333f3aaab1209c762155197d98bfa797b552c87520ef',
    'selection/G_direct_s20261008.json':'0867806f68414ccd6fb812939b98b6ed1a00bc273458f88cdada6406d081d908'}
P7 = 'ea2f76012f045e62fe194e8752bd6dcdd46e5818719214a9ab9f159d74ba1526'
MAN = 'MANIFEST.json'
GROUPS = tuple((s,p) for s in (20261006,20261007,20261008) for p in ('P_del','G_direct','H_cv'))

def names(s,p):
    stem = f'{p}_s{s}'
    keys = ('selection/'+stem+'.json',)
    if p != 'H_cv':
        keys += tuple(f'final/{stem}_{part}.{ext}' for part in ('standardizer','weights') for ext in ('json','bin'))
    return keys

FILES = tuple(k for g in GROUPS for k in names(*g))

def need(ok):
    if not ok:
        raise ValueError('own33 verification failed')

def pin(h):
    need(type(h) is str and re.fullmatch('[0-9a-f]{64}',h))
    return h

def sha(raw):
    need(type(raw) is bytes)
    return hashlib.sha256(raw).hexdigest()

def pack(obj):
    return json.dumps(obj,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')

def parse(raw):
    def unique(rows):
        need(len(dict(rows)) == len(rows))
        return dict(rows)
    def reject(_):
        raise ValueError('non-standard JSON')
    return json.loads(raw.decode('utf8'),object_pairs_hook=unique,parse_constant=reject)

def request(owner_sha, permit_sha, program_sha):
    return pack(dict(schema='wf-own33-request-1',host=HOST,root=ROOT,scope='own_base verification only',
                     owner_sha=pin(owner_sha),permit_sha=pin(permit_sha),program_sha=pin(program_sha),
                     pins=PINS,files=[MAN,*FILES]))

def _st(st):
    need(stat.S_ISREG(st.st_mode))
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns

def _read34():
    # Open each literal component without following links. No manifest-driven open.
    with ExitStack() as stack:
        def directory(name,parent=None):
            fd=os.open(name,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=parent)
            stack.callback(os.close,fd)
            return fd
        root=directory('/')
        for part in ROOT.split('/')[1:]:
            root=directory(part,root)
        dirs={'':root,'selection':directory('selection',root),'final':directory('final',root)}
        objects={}
        for key in (MAN,*FILES):
            group,_,name=key.rpartition('/')
            fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=dirs[group])
            stack.callback(os.close,fd)
            before=_st(os.fstat(fd))
            with os.fdopen(fd,'rb',closefd=False) as f:
                data=f.read()
            need(before[2]==len(data) and before==_st(os.fstat(fd)))
            objects[key]=(data,fd,before)
        for key,(_,fd,before) in objects.items():
            group,_,name=key.rpartition('/')
            need(_st(os.stat(name,dir_fd=dirs[group],follow_symlinks=False))==before==_st(os.fstat(fd)))
        return {k:v[0] for k,v in objects.items()}

def _arrays(sidecar,data,expected,layout):
    meta=parse(sidecar)
    need(set(meta)=={'arrays','bin_sha256','byte_order'} and meta['byte_order']=='little')
    need(meta['bin_sha256']==sha(data)==expected)
    rows=meta['arrays']
    need(type(rows) is list and len(rows)==len(layout))
    offset=0
    chunks={}
    for k,row in zip(sorted(layout),rows):
        dtype,shape=layout[k]
        need(pack(row)==pack(dict(key=k,dtype=dtype,shape=shape,offset=offset)))
        fmt={'int8':'<b','float64':'<d','float32':'<f'}[dtype]
        end=offset+math.prod(shape)*struct.calcsize(fmt)
        need(end<=len(data))
        chunks[k]=data[offset:end]
        need(all(math.isfinite(x) for x, in struct.iter_unpack(fmt,chunks[k])))
        offset=end
    need(offset==len(data))
    return chunks

def _check_group(s,p,b):
    # core.final_policy and save_arrays lines 801-853. No nested or OOF selection.
    keys=names(s,p)
    final=parse(b[keys[0]])['final']
    choice=final['chosen']
    need(type(choice) is dict and type(final['candidates']) is list and choice in final['candidates'])
    need(type(choice['grid']) is int and 1<=choice['grid']<=12)
    tau=choice['tau']
    need(tau in ('Infinity','-Infinity') or (type(tau) in (int,float) and math.isfinite(tau)))
    if p=='H_cv':
        need(choice['T'] is None)
        return
    need(type(choice['T']) is int and choice['T'] in (1000,3000,10000))
    need(type(final['final_seed']) is int and final['final_seed']==s*100+55)
    d={'P_del':43,'G_direct':111}[p]
    layout={k:('int8' if k=='mask' else 'float64',[d]) for k in ('mean','sd','mask')}
    std=_arrays(b[keys[1]],b[keys[2]],final['standardizer_file_sha256'],layout)
    sd=struct.unpack('<%dd'%d,std['sd'])
    need(min(sd)>=0 and bytes(x<1e-6 for x in sd)==std['mask'])
    need(sha(std['mean']+std['sd']+std['mask'])==final['standardizer_sha256'])
    weights={}
    for layer,n,shape in ((0,d,[d]),(1,64,[64,d]),(3,32,[32,64]),(5,1,[1,32])):
        weights[f'net.{layer}.bias']=('float32',[n])
        weights[f'net.{layer}.weight']=('float32',shape)
    _arrays(b[keys[3]],b[keys[4]],final['weights_file_sha256'],weights)

def _group(s,p,entries):
    # The manifest consumed by REF22 is a nine-way projection, never MANIFEST.json.
    return pack(dict(source='own_base',system=s,policy=p,files={k:pin(entries[k]['sha256']) for k in names(s,p)}))

def _summary(entries):
    need(set(entries)==set(FILES) and len(entries)==33)
    groups=[]
    for s,p in GROUPS:
        groups.append(dict(system=s,policy=p,sha256=sha(_group(s,p,entries))))
    for k,item in entries.items():
        need(set(item)=={'bytes','sha256','basis'})
        need(type(item['bytes']) is int and item['bytes']>0)
        need(item['basis']==('historical anchor' if k in ANCHORS else 'observed now'))
        if k in ANCHORS:
            need(item['sha256']==ANCHORS[k])
    return groups

def _inspect(b,request_bytes,lock_sha,started):
    need(set(b)=={MAN,*FILES})
    manifest=parse(b[MAN])
    # C11 historical witness in the list only. Never open the report.
    need(manifest['report_P7.json']['sha256']==P7)
    entries={}
    for k in FILES:
        item=dict(bytes=len(b[k]),sha256=sha(b[k]))
        need(pack(manifest[k])==pack(item))
        entries[k]=dict(item,basis='historical anchor' if k in ANCHORS else 'observed now')
    groups=_summary(entries)
    for s,p in GROUPS:
        _check_group(s,p,b)
    return pack(dict(schema='wf-own33-receipt-1',request=parse(request_bytes),lock_sha=pin(lock_sha),
                     start_ns=started,verified_ns=time.time_ns(),status='matched',
                     manifest=dict(bytes=len(b[MAN]),sha256=sha(b[MAN]),basis='observed now'),
                     p7_manifest_entry_sha=P7,entries=entries,groups=groups))

def verify(raw, *, owner_sha, permit_sha, program_sha, lock_sha, receipt_sha):
    """Only after independent authentication of the permit, spent lock and sealed SHA.
    Return REF22 raw['manifest'] bytes and independent_sha for each of nine groups.
    No detector of a fabricated signer is implied by checking a hash here.
    """
    need(sha(raw)==pin(receipt_sha))
    doc=parse(raw)
    need(pack(doc)==raw and set(doc)=={'schema','request','lock_sha','start_ns','verified_ns',
                                      'status','manifest','p7_manifest_entry_sha','entries','groups'})
    need(doc['schema']=='wf-own33-receipt-1' and doc['status']=='matched')
    need(pack(doc['request'])==request(owner_sha,permit_sha,program_sha) and doc['lock_sha']==pin(lock_sha))
    need(type(doc['start_ns']) is type(doc['verified_ns']) is int and 0<doc['start_ns']<=doc['verified_ns'])
    man=doc['manifest']
    need(set(man)=={'bytes','sha256','basis'} and man['basis']=='observed now' and pin(man['sha256']))
    need(type(man['bytes']) is int and man['bytes']>0 and doc['p7_manifest_entry_sha']==P7)
    need(pack(doc['groups'])==pack(_summary(doc['entries'])))
    return {(s,p):(_group(s,p,doc['entries']),g['sha256']) for (s,p),g in zip(GROUPS,doc['groups'])}

def collect(service, *, owner_sha, permit_sha, program_sha):
    """Private host only. Service checks origin and all approval anchors in request.
    claim_first consumes the exclusive permit before opening anything and returns
    the authenticated lock SHA. seal_first commits the exact private receipt once
    and returns the read-back SHA. Service retains failures, never clears a lock.
    """
    need(sys.platform=='linux' and socket.gethostname()==HOST and os.getuid()==os.geteuid()==1000090)
    req=request(owner_sha,permit_sha,program_sha)
    lock=pin(service.claim_first(req))
    start=time.time_ns()
    raw=_inspect(_read34(),req,lock,start)
    need(parse(raw)['verified_ns']>=start)
    sealed=pin(service.seal_first(lock,raw))
    need(sealed==sha(raw))
    return lock,sealed
