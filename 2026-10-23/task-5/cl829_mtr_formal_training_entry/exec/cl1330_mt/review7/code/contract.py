"""Pure role boundaries. Only 241 training paths are selected. No issuance."""
from pathlib import Path
from cpu_origin import BASE,CONFIG,sha,pack
from descriptor_bridge import START,PACKAGE,RELEASE,TABLES
from launch_cpu import require,digest,RUN,HOST,ROOT,ENV,CODE
from original import original
from roles import input_paths
from deps241 import ANCHOR,ANCHOR_SHA,CLUSTER,CLUSTER_SHA,SRC,FIXED,PRED,EXTRA
import os,stat
CLOSED='02227db63cf43b7e63c531eb980db853b00b037a73027230b9d68964313f7204'
EXIT='e7194d25d7b711b5b5e9610470f3911e174b3bb4c1c547e0419e1008f0bafca2'
PARENT='57d127c5041257e66fdba8d8e8b8c68535ee8661948cdc8c3b62739b96a9b8fe'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
TABLE_NAMES=('BINDINGS.tsv','ROOTS.tsv','IDENTITY241.tsv')
SIZES=dict(obj_trajs=32*21*39*4,obj_trajs_mask=32*21,obj_trajs_pos=32*21*3*4,
           obj_trajs_last_pos=32*3*4,map_polylines=768*20*29*4,map_polylines_mask=768*20,
           map_polylines_center=768*3*4)
APP=ROOT/'downstream'
DEVICES=('/dev/nvidia0','/dev/nvidiactl','/dev/nvidia-uvm')
def tables(root):
    raw=tuple((root/n).read_bytes() for n in TABLE_NAMES)
    require(tuple(map(sha,raw))==TABLES)
    return raw

def exact_model_files(pin,values):
    require(values['unitraj_root']==str(SRC) and values['interpreter_path']==str(PRED))
    require(values['mtr']['extra_purelib']==EXTRA)
    require(values['mtr']['anchors']['path']==str(ANCHOR) and values['mtr']['anchors']['sha256']==ANCHOR_SHA)
    cluster=str(CLUSTER.relative_to(SRC))
    if cluster in values['bound_source_sha256']:require(values['bound_source_sha256'][cluster]==CLUSTER_SHA)
    entry=BASE/CONFIG[int(pin['seed'])]/'entry_evo'
    files={}
    for prefix,mapping in [(entry,values['entry_code_sha256']),
                           (Path(values['unitraj_root']),values['bound_source_sha256'])]:
        for rel,h in mapping.items():
            p=prefix/rel
            require(not Path(rel).is_absolute() and '..' not in p.parts and digest(h))
            files[str(p)]=h
    for x in (values['mtr']['anchors'],values['method_yaml'],values['upstream_config_yaml']):
        require(digest(x['sha256']) and files.get(x['path'],x['sha256'])==x['sha256'])
        files[x['path']]=x['sha256']
    return files

def mounts(role,pin,rows,model):
    # Host and isolated path pairs. Never bind a data directory wholesale.
    seed=int(pin['seed'])
    if role in ('history','pair'):
        require(model is None)
        src=[p for p,h in input_paths(pin).values()]+[Path(r['train_mtr_241']) for r in rows]
        require(len(set(src))==103)
        result=[(p,p) for p in src]+[(ROOT/'origin/roster.private',Path('/index/roster.private'))]
        if role=='history':
            result.append((ROOT/'origin/identity.private',Path('/index/identity.private')))
        else:
            result.append((ROOT/(str(seed)+'_predict')/'out/predictions.private',Path('/input/predictions.private')))
        return result
    require(role=='predict' and model['uuid']==GPU and digest(model['sidecar']))
    src=original(pin)
    paths=[Path(src['checkpoint']),Path(src['sidecar']),input_paths(pin)['config'][0]]
    require(model['files'] and model['libraries'])
    require(model['files'].get(str(ANCHOR))==pin['anchors_sha256']==ANCHOR_SHA)
    require(all(model['files'].get(str(SRC/rel))==h for rel,h in FIXED.items()))
    entry=BASE/CONFIG[seed]/'entry_evo'
    for f,h in model['files'].items():
        p=Path(f)
        require(p.is_absolute() and str(p)==f and '..' not in p.parts and digest(h))
        require((p.parent==entry and p.suffix=='.py') or
                (SRC in p.parents and p.suffix in ('.py','.cu','.cpp','.h','.cuh','.cc','.hpp','.so','.yaml','.yml')) or
                (p==ANCHOR and h==ANCHOR_SHA) or (p==CLUSTER and h==CLUSTER_SHA))
        require(ROOT not in p.parents and not any(x in p.parts for x in ('products','converted_v2','membership_v1','runs')))
        paths.append(p)
    require(len(set(paths))==len(paths))
    return [(p,p) for p in paths]

def read_only(p):
    require(p.resolve(strict=True)==p and p.is_file() and os.statvfs(p).f_flag & os.ST_RDONLY)

def grant_hash(req,release):
    return sha(pack(dict(request=req,release=release)))
