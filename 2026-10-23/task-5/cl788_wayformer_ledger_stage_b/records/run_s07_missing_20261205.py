"""Seed-07-only caller of the unchanged full02 initial/certificate/delivery helpers."""
import argparse
from hashlib import sha256
import json,os
from pathlib import Path
import subprocess,sys,traceback

ROOT=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
WORK=ROOT/'seed_20261007'
PYTHON='/home/thsxw/cl464/venv310/bin/python'
SEED=20261007
MIG='MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
R6=ROOT/'bundle/run_full_ledger02.py'
R7=ROOT/'bundle_r7/run_full_ledger02_r7.py'
SOURCES={R6:'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a',
 R7:'6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d',
 ROOT/'coordinate_full02.py':'237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518',
 WORK/'DISPATCH_S07_MISSING_LEDGERS_20261205.md':'91b2d7f9970ca6a14b56473f41d4a74470490bd850c257db89510b8bd156aaa1',
 WORK/'PAIR_INPUT_BINDINGS.json':'c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb',
 WORK/'SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md':'6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=('launch','work'))
    parser.add_argument('--self-sha',required=True)
    args=parser.parse_args()
    if Path(__file__).resolve().parent!=WORK or Path(sys.executable).resolve()!=Path(PYTHON).resolve():
        raise ValueError('unexpected scope-controller location or interpreter')
    if sha256(Path(__file__).read_bytes()).hexdigest()!=args.self_sha:raise ValueError('scope controller differs')
    for p,want in SOURCES.items():
        if sha256(p.read_bytes()).hexdigest()!=want:raise ValueError('bound caller/authority differs: '+str(p))
    sys.path[:0]=[str(ROOT),str(ROOT/'bundle')]
    import coordinate_full02 as original
    base=original.base
    source=base.ensure_source()
    binding=base.read(source[2]['path'])
    process_env=binding['launch'][str(SEED)]['required_process_env']
    support=str(ROOT/'bundle/cl131_post_seed2_tools/tools')
    sys.path[:0]=[support,*process_env['PYTHONPATH'].split(os.pathsep)]
    base.install_imports()
    from run_stage_b_r6 import verify_bundle
    verify_bundle(base.BUNDLE,source[0]['path'],base.MANIFEST_SHA)
    base.bind(ROOT/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',original.R7_SHA)
    pair=base.read(WORK/'PAIR_INPUT_BINDINGS.json')['seeds'][str(SEED)]
    expected=binding['checkpoints'][str(SEED)]
    if (expected['path'],expected['sha256'],binding['launch'][str(SEED)]['sha256'])!=(pair['checkpoint_142']['path'],pair['checkpoint_142']['sha256'],pair['training_config_sha256']):
        raise ValueError('same-seed checkpoint/config bindings differ')
    identity=dict(seed=SEED,dispatch_sha256=SOURCES[WORK/'DISPATCH_S07_MISSING_LEDGERS_20261205.md'],
        scope_controller_sha256=args.self_sha,original_release_sha256=base.RELEASE_SHA,
        r6_manifest_sha256=base.MANIFEST_SHA,r7_manifest_sha256=original.R7_SHA,card=MIG)
    env=dict(os.environ,CUDA_VISIBLE_DEVICES=MIG,CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',
        PYTHONDONTWRITEBYTECODE='1',PYTHONBREAKPOINT='0',PYTHONHASHSEED=process_env['PYTHONHASHSEED'],
        PYTHONPATH=os.pathsep.join((support,process_env['PYTHONPATH'])))
    if args.mode=='launch':
        if any((WORK/n).exists() for n in ('initial.launch.json','initial.terminal.json','formal','S07_SCOPE.launch.json')):
            raise ValueError('existing initial/scope operation; reconcile instead of duplicating')
        final=base.final_checkpoint(SEED,expected)
        command=[PYTHON,'-B',str(Path(__file__).resolve()),'work','--self-sha',args.self_sha]
        with (WORK/'S07_SCOPE.stdout.txt').open('xb',buffering=0) as out,(WORK/'S07_SCOPE.stderr.txt').open('xb',buffering=0) as err:
            child=subprocess.Popen(command,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
        ticks=(Path('/proc')/str(child.pid)/'stat').read_text().split(') ',1)[1].split()[19]
        launch=dict(**identity,pid=child.pid,pid_start_ticks=ticks,command=command,time=base.now(),checkpoint=final)
        base.write(WORK/'S07_SCOPE.launch.json',launch);base.event('S07_SCOPE_LAUNCH',launch)
        return 0
    result=dict(**identity,pid=os.getpid())
    try:
        # WORK already contains this scope caller; run the unchanged native work entry.
        # Its native start helper only adds mkdir/Popen/launch metadata around this command.
        command=[PYTHON,'-B',str(R6),'work','initial',str(SEED)]
        with (WORK/'initial.runner.stdout.txt').open('xb',buffering=0) as out,(WORK/'initial.runner.stderr.txt').open('xb',buffering=0) as err:
            child=subprocess.Popen(command,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err)
        base.write(WORK/'initial.launch.json',dict(seed=SEED,phase='initial',pid=child.pid,command=command,time=base.now(),
            operator=base.bind(R6),manifest=source[0],entry=source[1],release_sha256=base.RELEASE_SHA,scope_controller=identity))
        base.event('S07_INITIAL_CHILD',dict(seed=SEED,pid=child.pid,command=command))
        rc=child.wait()
        original.ready_initial(WORK,SEED)
        if rc!=0:raise RuntimeError('native initial entry exited '+str(rc))
        checkpoint=base.read(WORK/'final_checkpoint.json')
        control=base.bind(WORK/'model_check.json')
        formal=base.ledger_ref(WORK,'formal',control,checkpoint['sha256'])
        ready=dict(**identity,time=base.now(),checkpoint=base.bind(WORK/'final_checkpoint.json'),
            formal=formal,header=base.bind(WORK/'formal/HEADER.json'),complete=base.bind(WORK/'formal/COMPLETE.json'),
            formal_step=base.bind(WORK/'formal.step.json'))
        base.write(WORK/'S07_FORMAL_READY.json',ready);base.event('S07_FORMAL_READY',ready)
        # Reuse the registered eight-worker certificate, serial-four audit, fallback,
        # comparison investigation gate, access_check and delivery exactly as released.
        outputs=original.certificate_route(WORK,SEED)
        delivery=original.delivery(WORK,SEED,*outputs)
        result.update(status='completed',delivery=delivery)
    except Exception as exc:
        traceback.print_exc();result.update(status='stopped',reason=f'{type(exc).__name__}: {exc}')
    result['time']=base.now()
    base.write(WORK/'S07_SCOPE.terminal.json',result);base.event('S07_SCOPE_END',result)
    return 0 if result['status']=='completed' else 1

if __name__=='__main__':sys.exit(main())
