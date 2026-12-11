"""Create fresh small fixtures; canonical dependency paths, original source bytes."""
from pathlib import Path
import base64,hashlib,importlib.util,io,json,os,shutil,sys,tarfile
ROOT=Path(__file__).resolve().parent;CODE=ROOT/'source08'
PROD=json.loads((ROOT/'production_config.json').read_bytes())
aliases={'cl131_post_seed2_tools/tools':PROD['paths']['cl131_root'],'cl152_seed2_oracle_descriptives/cl152_desc.py':PROD['paths']['desc'],
 'cl167_seed3_scoring_and_descriptives/cl167_wrap.py':PROD['paths']['desc_wrap'],'cl162_policy_pipeline_code/code/inputs/stat_inference.py':PROD['paths']['stat'],
 'cl100_f3_scorer':PROD['paths']['scorer'],'stageB/code/cl286_forward.py':PROD['paths']['forward']}
for name,dest in aliases.items():
    p=ROOT/name;assert not p.exists() and not p.is_symlink();assert Path(dest).exists()
    p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(dest,target_is_directory=Path(dest).is_dir())
sys.path[:0]=[str(CODE),str(ROOT/'test_sources')]
os.environ.update(CL286_CROSS_SCORER=PROD['paths']['cross_scorer'],OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5') or p.name=='DEV_TRUTH_ACCESS_LOG.md' or str(p).startswith(PROD['paths']['data']+'/'):raise AssertionError('real data forbidden')
sys.addaudithook(guard)
spec=importlib.util.spec_from_file_location('fixture',ROOT/'test_sources/fixture_distinct_scorers.py');F=importlib.util.module_from_spec(spec);sys.modules['fixture']=F;spec.loader.exec_module(F)
F.HERE=CODE;F.TASK=ROOT;F.WORKSPACE=ROOT
original=F.Roles
def canonical_paths(cfg,binding):
    for k in ('cl131_root','forward','desc','desc_wrap','wrap','cross','stat','cross_desc','cross_stat','scorer','cross_scorer'):cfg['paths'][k]=PROD['paths'][k]
    cfg['dependencies']={cfg['paths'][k]:F.digest(cfg['paths'][k]) for k in ('desc','cross','stat','forward')}
    for p,sha in cfg['dependencies'].items():assert sha==PROD['dependencies'][p],p
    cfg['paths']['run']=str(ROOT/'truth_run_01');cfg['launch']=dict(PROD['launch'],work=str(ROOT));cfg['desktop']=PROD['desktop']
    cfg['transport'].update(poll_seconds=2,reconnect_seconds=60,ack_wait_hours=1,heartbeat_seconds=30)
    return original(cfg,binding)
F.Roles=canonical_paths
if __name__=='__main__':
    inputs=ROOT/'inputs';inputs.mkdir()
    auth,cfg,binding=F.make_inputs(inputs,'success')
    shutil.copytree(inputs/'package',ROOT/'amendment04')
    for old,new in [('amendment04_deploy.tar','amendment04_deploy.tar'),('signed.md','CODE_FREEZE_CL286_AMENDMENT_04.md'),('bindings.json','fixture_bindings.json')]:shutil.copyfile(inputs/old,ROOT/new)
    members={}
    for p in sorted((ROOT/'amendment04').iterdir()):
        if p.is_file():members['amendment04/'+p.name]=p.read_bytes()
    members['CODE_FREEZE_CL286_AMENDMENT_04.md']=(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md').read_bytes()
    members['REPORT_CL286.md']=b'# CL540 isolated synthetic report\n'
    out=io.BytesIO()
    with tarfile.open(fileobj=out,mode='w') as tar:
        for name,body in sorted(members.items()):
            info=tarfile.TarInfo(name);info.size=len(body);info.mtime=0;tar.addfile(info,io.BytesIO(body))
    blob=out.getvalue()
    row=dict(root=str(ROOT),freeze_sha256=F.digest(ROOT/'CODE_FREEZE_CL286_AMENDMENT_04.md'),bindings_sha256=F.digest(ROOT/'fixture_bindings.json'),bindings_path=str(ROOT/'fixture_bindings.json'),package_source_sha256={p.name:F.digest(p) for p in CODE.glob('*.py')},archive_sha256=hashlib.sha256(blob).hexdigest(),members={n:hashlib.sha256(v).hexdigest() for n,v in members.items()},archive_base64=base64.b64encode(blob).decode())
    with (ROOT/'BUILT.json').open('x',encoding='utf-8') as f:json.dump({k:v for k,v in row.items() if k!='archive_base64'},f,indent=2)
    print('CL540_BUILT '+json.dumps(row),flush=True)
