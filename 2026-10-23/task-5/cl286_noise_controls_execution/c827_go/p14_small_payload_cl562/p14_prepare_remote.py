"""DRAFT: build isolated synthetic inputs, never production freezes or predictions."""
from pathlib import Path
import base64,copy,csv,hashlib,importlib.util,io,json,math,multiprocessing,os,shutil,sys,tarfile,time,traceback
ROOT=Path(__file__).resolve().parent
from cl822_scope import install_scope
install_scope(ROOT)
sys.path[:0]=[str(ROOT/'candidate'),str(ROOT)]
from p14_common import approval,install_io_guard,enforce_resources,write_new,digest,load
import cl286_analysis as AN
from cl286_roles import Roles
from cl286_runtime import csv_rows,save_new
def base_config(case):
    a,plan=approval();cfg=copy.deepcopy(load(ROOT/'production_config.json'))
    cfg['launch']['work']=str(case);cfg['paths']['run']=str(case/'truth_run_01')
    cfg['p14']=dict(case=case.name,reference_fixture=plan['small_reference_root'])
    if case.name not in ('F1','F2'):raise ValueError('N not authorized')
    cfg['paths']['data']=str(case/'data');cfg['training_watch']=a['training_watch']
    enforce_resources(cfg);return cfg
def build_small(case):
    prod=base_config(case);real=load(ROOT/'production_config.json')
    import h5py
    def deny(*a,**k):
        print('P14_DENIED preparation HDF5',file=sys.stderr,flush=True);raise AssertionError('real HDF5 forbidden')
    h5py.File=deny
    aliases={'cl131_post_seed2_tools/tools':real['paths']['cl131_root'],'cl152_seed2_oracle_descriptives/cl152_desc.py':real['paths']['desc'],'cl167_seed3_scoring_and_descriptives/cl167_wrap.py':real['paths']['desc_wrap'],'cl162_policy_pipeline_code/code/inputs/stat_inference.py':real['paths']['stat'],'cl100_f3_scorer':real['paths']['scorer'],'stageB/code/cl286_forward.py':real['paths']['forward']}
    for rel,target in aliases.items():
        p=case/rel;p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(target,target_is_directory=Path(target).is_dir())
    os.environ['CL286_CROSS_SCORER']=real['paths']['cross_scorer']
    import fixture_distinct_scorers as F
    F.HERE=ROOT/'candidate';F.TASK=case;F.WORKSPACE=case
    original=F.Roles
    def canonical(cfg,binding):
        for k in ('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer','cross_scorer'):cfg['paths'][k]=real['paths'][k]
        cfg['dependencies']={cfg['paths'][k]:digest(cfg['paths'][k]) for k in ('desc','cross','stat','forward')}
        return original(cfg,binding)
    F.Roles=canonical;inputs=case/'inputs';inputs.mkdir()
    try:_,cfg,binding=F.make_inputs(inputs,'success')
    finally:F.Roles=original
    cfg['launch']=prod['launch'];cfg['desktop']=prod['desktop'];cfg['transport']=prod['transport'];cfg['training_watch']=prod['training_watch'];cfg['free_bytes']=prod['free_bytes'];cfg['paths']['run']=prod['paths']['run'];cfg['p14']=prod['p14']
    cfg['p14']['amplitudes']=original(cfg,binding).F.AMPS
    return cfg,binding
def publish_case(case,cfg,binding):
    code=case/'amendment04';code.mkdir()
    for source in (ROOT/'candidate').rglob('*'):
        if source.is_file() and source.name not in ('config.json','manifest.json'):
            dest=code/source.relative_to(ROOT/'candidate');dest.parent.mkdir(parents=True,exist_ok=True)
            with dest.open('xb') as f:f.write(source.read_bytes())
    write_new(code/'config.json',cfg);manifest={p.relative_to(code).as_posix():digest(p) for p in sorted(code.rglob('*')) if p.is_file()};write_new(code/'manifest.json',manifest)
    tarpath=case/'amendment04_deploy.tar'
    with tarfile.open(tarpath,'x') as tar:
        for p in sorted(code.rglob('*')):
            if p.is_file():tar.add(p,arcname=p.relative_to(code).as_posix())
    freeze=case/'CODE_FREEZE_CL286_AMENDMENT_04.md';save_new(freeze,'SYNTHETIC P14 FIXTURE ONLY; NOT A PRODUCTION FREEZE\n```json\n'+json.dumps(dict(manifest_sha256=digest(code/'manifest.json'),package_sha256=digest(tarpath)))+'\n```\n')
    binding['freeze_sha256']=digest(freeze);write_new(case/'fixture_bindings.json',binding)
    for p in ROOT.glob('*.py'):
        if p.name!='p14_prepare_remote.py':
            with (case/p.name).open('xb') as f:f.write(p.read_bytes())
    save_new(case/'SYNTHETIC_NOT_RESULTS.txt','Synthetic P14 case '+case.name+'; no development HDF5 opens.\n')
    save_new(case/'REPORT_CL286.md','# P14 isolated synthetic report\n')
    members={p.relative_to(case).as_posix():p.read_bytes() for p in code.rglob('*') if p.is_file()}
    for name in ('CODE_FREEZE_CL286_AMENDMENT_04.md','REPORT_CL286.md'):members[name]=(case/name).read_bytes()
    stream=io.BytesIO()
    with tarfile.open(fileobj=stream,mode='w') as tar:
        for name,raw in sorted(members.items()):
            item=tarfile.TarInfo(name);item.size=len(raw);tar.addfile(item,io.BytesIO(raw))
    data=stream.getvalue();identity=dict(case=case.name,root=str(case),freeze_sha256=digest(freeze),bindings_sha256=digest(case/'fixture_bindings.json'),bindings_path=str(case/'fixture_bindings.json'),archive_sha256=hashlib.sha256(data).hexdigest(),members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()})
    write_new(case/'PREPARED.json',identity);print('P14_PREPARED '+json.dumps(dict(identity,archive_base64=base64.b64encode(data).decode())),flush=True)
def main():
    approval(starting=True);install_io_guard(ROOT);(ROOT/'preparation_records').mkdir();cases=ROOT/'cases';cases.mkdir()
    for name in ('F1','F2'):
        case=cases/name;case.mkdir();(case/'data').mkdir()
        # cfg paths and prediction data are finalized independently in each case.
        cfg,binding=build_small(case)
        enforce_resources(cfg);publish_case(case,cfg,binding)
if __name__=='__main__':main()
