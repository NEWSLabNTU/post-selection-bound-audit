"""Only synthetic memory objects. Stop unconditionally at the original A1 pin."""
import ast, csv, gzip, hashlib, io, json, re, sys
from numbers import Integral
from pathlib import PurePosixPath
from types import SimpleNamespace as NS
import numpy as np

def subset(buf, names, scope, name):
    body=[n for n in ast.parse(buf).body if isinstance(n,ast.FunctionDef) and n.name in names.split()]
    if {n.name for n in body}!=set(names.split()):
        raise ValueError('function set')
    exec(compile(ast.Module(body=body,type_ignores=[]),name,'exec',dont_inherit=True),scope)
    return scope

def literal(buf,name):
    node,=[a for a in ast.parse(buf).body if isinstance(a,ast.Assign) and
           isinstance(a.targets[0],ast.Name) and a.targets[0].id==name]
    return ast.literal_eval(node.value)

def h(data):
    return hashlib.sha256(data).hexdigest()

class ReachedA1(Exception): pass

def exercise(raw, adapter, slot, run_id, f3_id, variant):
    counts=dict(s03=0,matched=0,scene=0,compare=0,a1=0,open=0)
    common=subset(raw[5822],'canonical_json window_id',dict(json=json),'common.py')
    canon=common['canonical_json']
    producer=subset(raw[832],'deterministic_gzip_csv',dict(csv=csv,gzip=gzip,io=io),'builder.py')
    fields=literal(raw[832],'TARGET_FIELDS')
    # Irregular purely artificial ticks; no generated timestamp is supplied to a production program.
    ticks=[5*i+i*i+11 for i in range(81)]
    anchor=ticks[20]
    clock_hash=h(canon(ticks).encode())
    day='MOCKDAY_CAR'
    ident=('fake_yes',anchor,clock_hash)
    reg=h(canon([list(ident)]).encode())
    rows=[dict(recording_id=r,vehicle_day=day,actual_anchor_timestamp_us=anchor,
               model_timestamps_sha256=clock_hash) for r in ('fake_no','fake_yes')]
    if variant=='tail':
        ticks[-1]+=1
    timekey='relative' if variant=='key' else 'timestamps_us'
    scene=dict(metadata={'sdc_id':'toy',timekey:ticks},
               tracks={'toy':dict(type='VEHICLE',state=dict(valid=[1]*51))})
    header='recording_id,vehicle_day'
    line='fake_yes,'+day
    if variant=='extra':
        header+=',other'
        line+=',x'
    if variant=='day':line='fake_yes,OTHER_CAR'
    if variant=='all':line+='\nfake_no,'+day
    table=(header+'\n'+line+'\n').encode()
    matched='pair.csv.gz' if run_id==171 else 'pair.csv'
    files={'windows.gz':producer['deterministic_gzip_csv'](fields,rows),
           matched:gzip.compress(table,mtime=0) if matched.endswith('.gz') else table,
           'ego.py':b'e','elig.py':b'y','toy-manifest':b'm'}
    bindings=dict(a1=reg,scene_root='fake',files={role:[name,h(files[name])] for role,name in
        dict(windows='windows.gz',matched=matched,scorer='ego.py',eligibility='elig.py',
             scene_manifest='toy-manifest').items()})
    def bound(name,pin):
        if name==matched:counts['matched']+=1
        if h(files[name])!=pin:raise ValueError('fixture pin')
        return files[name]
    def receive(name,pin):
        counts['scene']+=1
        if (name,pin)!=('fake/only',h(b'scene')):raise ValueError('fixture scene')
        return scene
    es_id=subset(raw[818],'identity',{},'ego_scorer.py')['identity']
    def observed_identity(row):
        counts['compare']+=1
        return es_id(row)
    scorer=NS(identity=observed_identity)
    manifest={('fake_yes',anchor):dict(path='only',sha256=h(b'scene'))}
    gate=NS()
    vars(gate).update(csv=csv,gzip=gzip,hashlib=hashlib,io=io,re=re,np=np,Integral=Integral,
        canonical_json=canon,window_id=common['window_id'],_bound=bound,
        CB=NS(read_manifest=lambda name:manifest),NR=NS(load_scene_bytes=receive,
        unpickle_scene=lambda value:(value,None)),load_ego_scorer=lambda *args:(scorer,object()))
    subset(raw[7936], '_require _hash _text _digest _table split_vehicle_day identity wid_of '
        'read_window_list read_matched authority_from_scene _check_assembly',vars(gate),'cl149_gate.py')
    key=dict(recording_id='fake_yes',anchor_us=anchor,center_id='toy')
    meta=dict(key=key,window_id='toy-wid',vehicle_day=day,actions=[dict(kind='S0')])
    class Predictions:
        kept=[None]
        def __iter__(self):return iter(([None],[None],[None]))
    ledger=NS(header={'cache_sha256':'cache','model':{'checkpoint_sha256':'checkpoint'}},
              sha256='fake-formal',windows=[meta],read_predictions=lambda m:Predictions())
    window=NS(key=key,maps=dict(track_index_to_predict=0),
              s0=dict(obj_trajs=np.zeros((1,1,2)),obj_trajs_mask=np.ones((1,1))))
    f3=subset(raw[f3_id],'require load_sources assemble',
         dict(gate=gate,canonical_json=canon,hashlib=hashlib,Path=PurePosixPath,
              file_sha=lambda p:h(files[p]),load_cache_index=lambda *a:dict(windows=[meta]),
              load_window=lambda *a:window,six_kept=lambda *a:None),'f3_inputs.py')
    path=slot['bundle']+'/scoring_entries.py'
    ref=dict(path=slot['bundle']+'/S03_INPUTS.json',sha256=adapter.S03_B)
    if variant=='pin':ref['sha256']=h(b'wrong')
    req=dict(formal={},split='dev',destination='fake-primary',backup='fake-backup',
             f3_inputs=ref,cache=None,a1={'sentinel':1})
    def pinned(value):
        if value is ref:
            counts['s03']+=1
            return bindings
        if value is req['a1']:
            counts['a1']+=1
            if sys.gettrace() is not None:raise RuntimeError('trace retained')
            raise ReachedA1()
        raise RuntimeError('unexpected mock read')
    def no_access(*args):
        counts['open']+=1
        raise RuntimeError('forbidden')
    scope=dict(__file__=path,gate=gate,Path=PurePosixPath,assemble=f3['assemble'],require=f3['require'],
               FORMAL='fake-formal',CHECKPOINT='checkpoint',SEED=slot['seed'],
               ledger_from=lambda *a:ledger,unlocks=lambda *a:(None,None),check_preconditions=lambda *a:None,
               pinned=pinned,open_access=no_access)
    run=subset(raw[run_id],'run',scope,path)['run']
    api=NS(modules={'cl149_gate':gate},settrace=sys.settrace,gettrace=sys.gettrace)
    if variant=='module':api.modules['cl149_gate']=NS(**vars(gate))
    def bridge():
        run('f3',req)
    def first(frame,event,arg):
        if frame.f_code is bridge.__code__ and event=='call':
            adapter.arm_before_open(api,scope,h(raw[run_id]))
        return None
    if sys.gettrace() is not None:raise RuntimeError('trace already present')
    try:
        sys.settrace(first)
        bridge()
        label='unbounded'
    except ReachedA1:
        label='A1 boundary'
    except (KeyError,ValueError) as e:
        label=e.args[0]
    finally:
        sys.settrace(None)
    return label,tuple(counts.values())
