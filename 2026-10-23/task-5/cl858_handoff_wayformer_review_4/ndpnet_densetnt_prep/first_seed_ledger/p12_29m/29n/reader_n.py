"""Custodian-side candidate. No path opens, CLI, labels, training or scoring.
open_member(role, digest) must be the existing audited, isolated capability.
It owns pre-open authentication, immutable handles, release checks and the log.
"""
from hashlib import sha256
import json
import numpy as np
import ndp_m as old
import preflight_n as admin
from preflight_n import KEYS,identity,need,REFERENCE


def _unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs),'duplicate-field')
    return d


def _table(source,role,pin,lines):
    with source(role,pin) as f:
        raw=f.read()
    need(type(raw) is bytes and sha256(raw).hexdigest()==pin,'member-bytes')
    if lines:
        return [json.loads(b,object_pairs_hook=_unique) for b in raw.splitlines()]
    return json.loads(raw,object_pairs_hook=_unique)


def _index(rows,key):
    d={r[key]:r for r in rows}
    need(len(d)==len(rows),'duplicate-window')
    return d


def _join(fetch,members,ref,view,support):
    native,cache,features=(_table(fetch,k,members[k],True) for k in admin.BASE)
    src=_index(native,'window_id')
    cache=_index(cache,'window_id')
    feats=_index(features,'id')
    need(len(src)==ref['windows'] and set(src)==set(cache)==set(feats),'coverage')
    lexical={key:i for i,key in enumerate(sorted(src,key=lambda k:k.encode()))}
    full=sorted(src,key=lambda k:cache[k]['superset_index'])
    order=[[k,cache[k]['superset_index'],lexical[k]] for k in full]
    need(all(type(r[1]) is int and r[1]>=0 for r in order) and
         len(set(r[1] for r in order))==len(full) and
         identity(order)==ref['INPUTS']['order_sha'],'registered-order')
    need(identity([[k,old.r.fold(k)] for k in full])==ref['INPUTS']['folds'],'registered-folds')
    need(view.cell=='NDPNet' and view.name=='F0-29' and view.columns==old.COLUMNS,'view')
    keep=set(view.axis)
    need(tuple(k for k in full if k in keep)==view.axis and len(view.pins)==len(keep)
         and identity(list(zip(view.axis,view.pins)))==support,'final-support')
    anchors=[]
    history=[]
    for key,pin in zip(view.axis,view.pins):
        n,c,h=src[key],cache[key],feats[key]
        need(n['scenario_id']==c['scenario_id']==key and c['status']=='cached','cache-join')
        need(n['sdc_id']==n['roster'][0] and n['anchor']==20,'anchor')
        need(n['actions']==1+2*(len(n['roster'])-1)+31*len(n['outside']),'actions')
        anchors.append(old.Anchor(key,c['superset_index'],old.r.fold(key),pin,
                                  tuple(n['roster']),tuple(n['outside']),tuple(n['pose'])))
        z=h['history']
        history.append(dict(id=key,fold=h['fold'],slot_ids=tuple(z['slot_ids']),
            cand_ids=tuple(z['cand_ids']),N=h['N'],L=h['L'],eligible_context=h['eligible_context'],
            context=np.asarray(h['context'],dtype='f8'),speed=h['speed']))
    need(sum(bool(n['outside']) for n in native)==ref['live'],'live-count')
    return src,tuple(anchors),tuple(history)


def _manifest(m,entry,b,src,ref,axis):
    need(m['model']=='ndpnet' and m['seed']==entry['seed'] and m['status']=='PASS'
         and m['source']['checkpoint_sha256']==b['checkpoint'],'manifest-identity')
    need(all(m[k]==entry[k] for k in ('file','bytes','sha256')) and m['row_bytes']==2933
         and m['rows']==ref['rows'] and m['verified_windows']==ref['windows'],'manifest-size')
    by=_index(m['windows'],'window_id')
    need(tuple(by)==tuple(src),'physical-windows')
    offset=0
    for k,r in by.items():
        need(type(r['first']) is type(r['rows']) is int and r['first']==offset
             and r['rows']==src[k]['actions'] and r['rows']>0 and
             all(admin.digest(r[t]) for t in ('key_sha256','stream_sha256')),'span')
        offset+=r['rows']
    need(offset==m['rows'],'span-total')
    return tuple(tuple(by[k][t] for t in ('window_id','first','rows','key_sha256','stream_sha256'))
                 for k in axis)


def _blocks(fetch,role,pin,rows,total):
    # One verified handle. Physical order may differ from the registered final axis.
    with fetch(role,pin) as f:
        need(f.seek(0,2)==total,'stream-size')
        for k,first,n,_,_ in rows:
            need(f.seek(2933*first)==2933*first,'offset')
            block=f.read(2933*n)
            need(len(block)==2933*n,'short-read')
            yield k,block


def _assemble(first,landed,evidence,expected,fetch,ref):
    members=admin._match(first,landed,evidence,ref)
    src,anchors,history=_join(fetch,members,ref,expected,evidence['support_sha'])
    seeds=[]
    packets=[]
    try:
        for k,entry in zip(KEYS,landed):
            b=first['ledgers'][k]
            manifest=_table(fetch,'manifest/'+k,b['manifest_sha'],False)
            rows=_manifest(manifest,entry,b,src,ref,expected.axis)
            seeds.append(old.Seed(int(k),b['checkpoint'],b['payload'],rows))
            stream=_blocks(fetch,'stream/'+k,b['payload'],rows,entry['bytes'])
            packets.append(old.Packet(first['binding'],int(k),b['checkpoint'],entry['sha256'],stream))
        scope=old.Scope(first['binding'],'F0-29',anchors,tuple(seeds))
        return old.project(scope,history,tuple(packets))
    finally:
        for p in packets:
            p.rows.close()


class Reader:
    """One instance per externally approved attempt. No retry or extra stream."""
    def __init__(self,first,landed,evidence,expected_view,open_member):
        self._request=(first,landed,evidence,expected_view,open_member)
        self.view=expected_view

    def read(self):
        request=self._request
        need(request is not None,'consumed')
        self._request=None
        return _assemble(*request,REFERENCE)

    def read_basis(self):
        return old.basis(self.read(),self.view)
