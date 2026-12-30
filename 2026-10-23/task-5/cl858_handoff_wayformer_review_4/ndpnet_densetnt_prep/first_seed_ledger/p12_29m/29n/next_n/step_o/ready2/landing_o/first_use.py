"""Custodian memory only. No signature, grant, opening of members or CLI.
Inputs must already be authenticated, current, immutable and protected by
the original owner. Scope here is the nine P12 roles, not a path discovery API.
"""
import os, stat
from pathlib import PurePosixPath
from copy import deepcopy
SEEDS=('20261006','20261007','20261008')
BASE={'native':'roster','cache':'cache_sha','features':'features_sha'}

def need(ok,reason):
    if not ok:raise ValueError(reason)

def held_stat(parents,role,path):
    """POSIX. parents: role -> (verified absolute parent, held dir fd).
    Caller keeps the verified, immutable ancestor chain through the worker.
    No fallback if unavailable. Never read the content or follow leaf links."""
    folder,fd=parents[role]
    p=PurePosixPath(path)
    need(str(p.parent)==folder and p.name not in ('','.','..') and
         type(fd) is int and fd>=0,'parent')
    return os.stat(p.name,dir_fd=fd,follow_symlinks=False)

def project(J,*,paired,reference,landing_pin,locks,listed,epoch,metadata):
    """J = pinned join2. paired = output of the original pair_n2.pair on
    authenticated admin buffers. locks = approved original registry. listed
    = independently verified C1249 projection over all signed names and
    isolation scopes, never inferred from a member. Exclude mixed or unknown
    scopes before supplying the projection. Metadata is an authorized callback.
    Does not require old device identities. No grant objects issued here.
    """
    need(type(epoch) is str and epoch and listed['epoch']==epoch and
         listed['request_sha']==J.REQUEST,'attempt')
    need(listed['reference_sha']==reference['REF_SHA'] and
         listed['landing_sha']==landing_pin==locks['landing'] and
         J.pin(landing_pin) and J.pin(listed['reference_sha']),'administration')
    refs,items=paired
    need(set(refs)==set(SEEDS) and tuple(x['seed'] for x in items)==tuple(map(int,SEEDS)),'pair')
    expected={r:reference['INPUTS'][k] for r,k in BASE.items()}
    nested={}
    lengths={}
    for s,item in zip(SEEDS,items):
        m,v='manifest/'+s,'stream/'+s
        need(locks[s]['manifest']==item['manifest_sha256']==refs[s]['manifest_sha']
             and item['sha256']==refs[s]['payload'],'pair-pin')
        expected[m],expected[v]=locks[s]['manifest'],refs[s]['payload']
        lengths[m],lengths[v]=item['manifest_bytes'],item['bytes']
        nested[m]=dict(source=locks['scripts']['FACTS.tsv'],receipt=locks[s]['receipt'],
                       readback=locks[s]['readback'])
    need(tuple(expected)==J.ROLES and set(listed['files'])==set(listed['proofs'])==set(expected),'scope')
    paths={listed['reference'],listed['landing'],listed['observer']}
    need(len(paths)==3 and all(J.absolute(p) for p in paths),'admin-path')
    # Complete this pass across ALL roles before asking even for metadata.
    for r,h in expected.items():
        f,p=listed['files'][r],listed['proofs'][r]
        need(J.absolute(f['path']) and f['path'] not in paths,'alias')
        paths.add(f['path'])
        need(J.pin(h) and p['epoch']==epoch and f['sha256']==p['sha256']==h
             and p['isolated_no_label'] is True,'whole')
        cover=nested.get(r,{})
        need(set(p['embedded'])==set(cover),'nested')
        for k,z in cover.items():
            item=p['embedded'][k]
            need(J.pin(z) and item['sha256']==z and item['isolated_no_label'] is True,'embedded')
    witness=deepcopy({k:listed[k] for k in ('epoch','request_sha','reference','reference_sha',
                        'landing','landing_sha','observer','proofs')})
    witness['files']={}
    seen=set()
    for r,h in expected.items():
        path=listed['files'][r]['path']
        current=metadata(r,path)
        ident=[current.st_dev,current.st_ino,current.st_size,current.st_mtime_ns]
        need(stat.S_ISREG(current.st_mode) and all(type(i) is int for i in ident)
             and tuple(ident[:2]) not in seen,'identity')
        need(r not in lengths or ident[2]==lengths[r],'length')
        seen.add(tuple(ident[:2]))
        witness['files'][r]=dict(path=path,sha256=h,id=ident)
    return witness

def compare(J,control,witness,terms,epoch,last_check_ns):
    """Original controller compares its immutable candidate before release.
    Neither object is a signature. Keep original authorization and fd checks."""
    need(control['observer']==witness['observer'],'observer')
    return J.members(control,witness,terms,epoch,last_check_ns)
