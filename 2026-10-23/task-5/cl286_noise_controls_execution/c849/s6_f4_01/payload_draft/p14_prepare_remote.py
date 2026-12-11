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
    resources=load(ROOT/'RESOURCE_CONFIG.json')
    cfg.update(resources)
    cfg['launch']=dict(resources['launch'],work=str(case))
    cfg['paths']['run']=str(case/'truth_run_01')
    cfg['p14']=dict(case=name,reference_fixture=load(ROOT/'PLAN.json')['small_reference_root'])
    for rel,sha in load(ROOT/'CODE_DEPS.json').items():
        cfg['dependencies'][str(deps/rel)]=sha
    cfg['p14']['amplitudes']=fixture.Roles(cfg,binding).F.AMPS
    enforce_resources(cfg)
    publish(case,source,cfg,binding,version)

def publish(case,source,cfg,binding,version):
    code=case/'amendment04'
    code.mkdir()
    for rel,expected in load(ROOT/'CANDIDATE_EXECUTABLE_MEMBERS.json')[version].items():
        origin=source/rel
        if digest(origin)!=expected: raise ValueError(rel)
        dest=code/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as out: out.write(origin.read_bytes())
    write_new(code/'config.json',cfg)
    manifest={p.relative_to(code).as_posix():digest(p) for p in sorted(code.rglob('*')) if p.is_file()}
    write_new(code/'manifest.json',manifest)
    archive=case/'amendment04_deploy.tar'
    with tarfile.open(archive,'x') as tar:
        for path in sorted(code.rglob('*')):
            if path.is_file(): tar.add(path,arcname=path.relative_to(code).as_posix())
    freeze=case/'CODE_FREEZE_CL286_AMENDMENT_04.md'
    with freeze.open('x',encoding='utf8') as out:
        out.write('SYNTHETIC FIXTURE ONLY\n'+chr(96)*3+'json\n'+json.dumps(dict(manifest_sha256=digest(code/'manifest.json'),package_sha256=digest(archive)))+'\n'+chr(96)*3+'\n')
    binding['freeze_sha256']=digest(freeze)
    write_new(case/'fixture_bindings.json',binding)
    for filename in ('p14_common.py','p14_runtime.py','p14_roles.py','p14_entry.py','p14_writer.py','fixture_distinct_scorers.py','f4_hooks.py','f4_witness.py','p14_compare.py','f4_main_auth.py','f4_main_driver.py','cl822_scope.py'):
        with (case/filename).open('xb') as out: out.write((ROOT/filename).read_bytes())
    for filename,body in [('REPORT_CL286.md','# Isolated synthetic report\n'),('SYNTHETIC_NOT_RESULTS.txt','S6 synthetic fixture only\n')]:
        with (case/filename).open('x',encoding='utf8') as out: out.write(body)
    members={p.relative_to(case).as_posix():p.read_bytes() for p in code.rglob('*') if p.is_file()}
    for filename in (freeze.name,'REPORT_CL286.md'):
        members[filename]=(case/filename).read_bytes()
    stream=io.BytesIO()
    with tarfile.open(fileobj=stream,mode='w') as tar:
        for filename,body in sorted(members.items()):
            item=tarfile.TarInfo(filename);item.size=len(body)
            tar.addfile(item,io.BytesIO(body))
    data=stream.getvalue()
    identity=dict(case=case.name,root=str(case),version=version,truth_sha256=manifest['cl286_truth.py'],runtime_sha256=manifest['cl286_runtime.py'],freeze_sha256=digest(freeze),bindings_sha256=digest(case/'fixture_bindings.json'),bindings_path=str(case/'fixture_bindings.json'),archive_sha256=hashlib.sha256(data).hexdigest(),members={n:hashlib.sha256(body).hexdigest() for n,body in members.items()})
    write_new(case/'PREPARED.json',identity)
    print('P14_PREPARED '+json.dumps(dict(identity,archive_base64=base64.b64encode(data).decode())),flush=True)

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
