"""Offline immutable snapshot access; no native predictor or raw nuPlan required."""
import os
import sys
from pathlib import Path
HERE=Path(__file__).absolute().parent
WORKSPACE=HERE.parents[1]
sys.path.insert(0,str(WORKSPACE/'work/torch271'))
sys.path.insert(0,str(WORKSPACE/'outputs/cross_backbone_validation'))
sys.path.insert(0,str(WORKSPACE/'outputs/wf_diagnostics'))
from cross_backbone.common import read,sha,load_npz
SNAPSHOT=WORKSPACE/'work/objective_snapshot'

def config(path):
    c=read(path);c['run_root']=str(SNAPSHOT/'formal_reference')
    assert c['K']=={'SF':18,'WF':19} and c['selector_device']=='cpu'
    assert c['training']['updates']==100 and c['training']['pairs']==512
    expected=read(SNAPSHOT/'SHA256_MANIFEST.json')
    for relative,h in expected.items():assert sha(SNAPSHOT/relative)==h
    return c

def panel(c):return read(SNAPSHOT/'panel.json')

def require_alignment(c):
    p=panel(c);assert len(p['scene_order'])==len(set(p['scene_order']))==100
    for split in p['splits'].values():
        train,test=map(set,(split['outer_train'],split['outer_test']))
        assert len(train)==80 and len(test)==20 and not train&test
        assert train|test==set(p['scene_order'])

def feature_path(name,fold,part,sid):return SNAPSHOT/'features'/name/str(fold)/part/(sid+'.npz')

def feature(c,name,fold,part,sid):
    x=load_npz(feature_path(name,fold,part,sid))['X']
    assert x.dtype.name=='float32' and x.shape[1]==184
    return x

def verified_gain(c,name,sid):
    path=Path(c['run_root'])/'gains'/name/(sid+'.npz')
    meta=read(path.with_suffix('.json'))
    assert sha(path)==next(iter(meta['files'].values()))
    return load_npz(path)
