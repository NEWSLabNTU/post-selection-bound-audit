"""Build small synthetic cases with fresh per-version imports and local-only dependency bindings."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tarfile

from p14_common import CASES, approval, bundle_root, digest, enforce_resources, install_io_guard, load, write_new

ROOT=bundle_root()
install_io_guard(ROOT)
from cl822_scope import install_scope
install_scope(ROOT)

def prepare(name):
    if name not in CASES: raise ValueError(name)
    case=ROOT/'cases'/name
    case.mkdir()
    version='revision11' if name=='F4old' else 'revision12'
    source=ROOT/version
    if sys.modules.get('cl286_truth') or sys.modules.get('cl286_roles'):
        raise ValueError('candidate must be imported in a fresh interpreter')
    sys.path.insert(0,str(source))
    import h5py
    def no_h5(*args,**kwargs):
        raise AssertionError('HDF5 forbidden during fixture preparation')
    h5py.File=no_h5
    import fixture_distinct_scorers as fixture
    import cl286_truth as native
    if Path(native.__file__).resolve()!=source/'cl286_truth.py':
        raise ValueError('candidate version differs')
    deps=ROOT/'source'
    os.environ['CL286_CROSS_SCORER']=str(deps/'cross_scorer')
    fixture.HERE=source
    fixture.TASK=fixture.WORKSPACE=deps
    inputs=case/'inputs'
    inputs.mkdir()
    _,cfg,binding=fixture.make_inputs(inputs,'success')
    cfg['paths']['cross_desc']=str(deps/'cross/cl152_desc.py')
    cfg['paths']['cross_stat']=str(deps/'cross/stat_inference.py')
    resources=load(ROOT/'RESOURCE_CONFIG.json')
    cfg.update(resources)
    cfg['launch']=dict(resources['launch'],work=str(case))
    cfg['paths']['run']=str(case/'truth_run_01')
    cfg['p14']=dict(case=name,reference_fixture=load(ROOT/'PLAN.json')['small_reference_root'])
    for rel,sha in load(ROOT/'CODE_DEPS.json').items():
        cfg['dependencies'][str(deps/rel)]=sha
    cfg['p14']['amplitudes']=fixture.Roles(cfg,binding).F.AMPS
    enforce_resources(cfg)
    from case_archive import publish
    receipt=publish(case,source,cfg,binding,version,ROOT)
    print('P14_PREPARED '+json.dumps(receipt),flush=True)

def main():
    approval(starting=True)
    if len(sys.argv)==3 and sys.argv[1]=='--one':
        prepare(sys.argv[2]);return
    if len(sys.argv)!=1: raise ValueError('unsupported arguments')
    (ROOT/'preparation_records').mkdir()
    (ROOT/'cases').mkdir()
    for name in CASES:
        subprocess.run([sys.executable,'-B',__file__,'--one',name],check=True)

if __name__=='__main__':
    main()
