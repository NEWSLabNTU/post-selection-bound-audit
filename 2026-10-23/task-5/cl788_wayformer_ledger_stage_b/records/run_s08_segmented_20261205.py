"""08 initial shares with 07; 08 certificate waits for 07's complete disposition."""
import argparse,json,os,signal,subprocess,sys,time,traceback
from pathlib import Path
import cl788_s08_shared_admission_v1 as policy
ROOT=policy.ROOT;WORK=policy.WORK;SEED=20261008

def environment(base,binding,cfg,release_sha):
    original=binding['launch'][str(SEED)]['required_process_env']
    return dict(os.environ,CUDA_VISIBLE_DEVICES=policy.MIG,CUDA_DEVICE_ORDER='PCI_BUS_ID',CUBLAS_WORKSPACE_CONFIG=':4096:8',
        PYTHONDONTWRITEBYTECODE='1',PYTHONBREAKPOINT='0',PYTHONHASHSEED=original['PYTHONHASHSEED'],
        PYTHONPATH=os.pathsep.join((str(WORK),str(ROOT/'bundle/cl131_post_seed2_tools/tools'),original['PYTHONPATH'])),
        CL788_S08_RELEASE=str(WORK/'S08_SEGMENTED_RELEASE.json'),CL788_S08_RELEASE_SHA=release_sha)
def stop_own_group(child,stamp):
    actual=policy.process(child.pid)
    if actual is None:return
    if actual['command']!=stamp['command'] or actual['start_ticks']!=stamp['pid_start_ticks'] or os.getpgid(child.pid)!=child.pid:raise ValueError('08 initial group identity changed')
    os.killpg(child.pid,signal.SIGTERM)
    try:child.wait(timeout=5)
    except subprocess.TimeoutExpired:
        os.killpg(child.pid,signal.SIGKILL);child.wait()
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('mode',choices=('launch','work','initial'));parser.add_argument('--release-sha',required=True);opts=parser.parse_args()
    cfg=policy.load(WORK/'S08_SEGMENTED_RELEASE.json',opts.release_sha)
    if Path(__file__).resolve().parent!=WORK or Path(sys.executable).resolve()!=Path(cfg['python']).resolve():raise ValueError('08 interpreter/location differs')
    sys.path[:0]=[str(ROOT),str(ROOT/'bundle')]
    import coordinate_full02 as original
    base=original.base
    for path,want in cfg['original_files'].items():
        if policy.digest(path)!=want:raise ValueError('original caller differs: '+path)
    source=base.ensure_source();binding=base.read(source[2]['path'])
    required=binding['launch'][str(SEED)]['required_process_env']
    sys.path[:0]=[str(ROOT/'bundle/cl131_post_seed2_tools/tools'),*required['PYTHONPATH'].split(os.pathsep)]
    base.install_imports()
    from run_stage_b_r6 import verify_bundle
    verify_bundle(base.BUNDLE,source[0]['path'],base.MANIFEST_SHA)
    base.bind(ROOT/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',original.R7_SHA)
    pair=base.read(WORK/'PAIR_INPUT_BINDINGS.json')['seeds'][str(SEED)]
    if binding['launch'][str(SEED)]['sha256']!=pair['training_config_sha256']:raise ValueError('08 config differs from input inventory')
    env=environment(base,binding,cfg,opts.release_sha)
    identity=dict(seed=SEED,execution_version='s08_segmented_sharing_v1',release_sha256=opts.release_sha,scope_controller_sha256=policy.digest(__file__),
        resource_policy_sha256=policy.digest(policy.__file__),original_release_sha256=base.RELEASE_SHA,r6_manifest_sha256=base.MANIFEST_SHA,r7_manifest_sha256=original.R7_SHA,card=policy.MIG)
    if opts.mode=='initial':
        policy.install_parent(base,cfg)
        old_source=base.ensure_source
        def shared_source():
            rows=list(old_source());rows[1]=base.bind(WORK/'run_s08_stage_shared_v1.py',cfg['files']['run_s08_stage_shared_v1.py']);return tuple(rows)
        base.ensure_source=shared_source
        os.environ.update(env)
        return base.run_work(SEED,'initial')
    if opts.mode=='launch':
        if any((WORK/n).exists() for n in ('initial.launch.json','S08_SCOPE.launch.json','formal','initial.terminal.json')):raise ValueError('existing 08 initial operation; do not duplicate')
        final=base.final_checkpoint(SEED,None)
        if (final['path'],final['sha256'])!=(pair['checkpoint_142']['path'],pair['checkpoint_142']['sha256']):raise ValueError('08 checkpoint differs')
        capacity=policy.admission(cfg,'scope_launch')
        command=[cfg['python'],'-B',str(Path(__file__).resolve()),'work','--release-sha',opts.release_sha]
        with (WORK/'S08_SCOPE.stdout.txt').open('xb',buffering=0) as out,(WORK/'S08_SCOPE.stderr.txt').open('xb',buffering=0) as err:
            child=subprocess.Popen(command,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
        stamp=dict(**identity,pid=child.pid,pid_start_ticks=policy.process(child.pid)['start_ticks'],command=command,time=base.now(),checkpoint=final,admission=capacity)
        base.write(WORK/'S08_SCOPE.launch.json',stamp);base.event('S08_SCOPE_LAUNCH',stamp);return 0
    result=dict(**identity,pid=os.getpid())
    try:
        command=[cfg['python'],'-B',str(Path(__file__).resolve()),'initial','--release-sha',opts.release_sha]
        with (WORK/'initial.runner.stdout.txt').open('xb',buffering=0) as out,(WORK/'initial.runner.stderr.txt').open('xb',buffering=0) as err:
            child=subprocess.Popen(command,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
        stamp=dict(**identity,phase='initial',pid=child.pid,pid_start_ticks=policy.process(child.pid)['start_ticks'],command=command,time=base.now())
        base.write(WORK/'initial.launch.json',stamp);base.event('S08_INITIAL_CHILD',stamp)
        while child.poll() is None:
            trigger=policy.handoff_needed(cfg)
            if trigger:
                stop_own_group(child,stamp)
                base.write(WORK/'S08_HANDOFF_STOP.json',dict(**identity,time=base.now(),trigger=trigger,initial_launch=stamp,exit_code=child.returncode,
                    disposition='08 own process group stopped to release 07 audit; preserve durable window receipts for the existing approved new-directory resume route.'))
                raise RuntimeError('08 stopped for 07 audit handoff; existing durable windows retained for resume')
            time.sleep(.2)
        status=base.read(WORK/'initial.terminal.json')
        if child.returncode!=0 or (status['pid'],status['seed'],status['status'])!=(child.pid,SEED,'completed'):raise RuntimeError('08 initial stopped: '+str(status.get('reason')))
        checkpoint=base.read(WORK/'final_checkpoint.json');control=base.bind(WORK/'model_check.json')
        formal=base.ledger_ref(WORK,'formal',control,checkpoint['sha256'])
        ready=dict(**identity,time=base.now(),checkpoint=base.bind(WORK/'final_checkpoint.json'),formal=formal,header=base.bind(WORK/'formal/HEADER.json'),complete=base.bind(WORK/'formal/COMPLETE.json'),formal_step=base.bind(WORK/'formal.step.json'))
        base.write(WORK/'S08_FORMAL_READY.json',ready);base.event('S08_FORMAL_READY',ready)
        base.event('S08_WAIT_07',dict(seed=SEED,time=base.now(),reason='08 certificate waits for 07 serial audit, comparison and final disposition'))
        seven=ROOT/'seed_20261007'
        while not (seven/'S07_SCOPE.terminal.json').is_file():time.sleep(20)
        terminal=base.read(seven/'S07_SCOPE.terminal.json')
        if terminal['seed']!=20261007 or terminal['status']!='completed':raise RuntimeError('07 has not completed its disposition: '+str(terminal.get('reason')))
        delivery=base.read(terminal['delivery']['path']);base.bind(terminal['delivery']['path'],terminal['delivery']['sha256'])
        access=delivery['artefacts']['access_check'];base.bind(access['path'],access['sha256']);decision=base.read(access['path'])
        if delivery['seed']!=20261007 or delivery['card']!=policy.MIG or (decision['status'],decision['comparison'])!=('settled','include'):raise ValueError('07 final delivery/disposition differs')
        # Parent remained on CPU; the original 08 certificate route keeps its idle gate.
        outputs=original.certificate_route(WORK,SEED)
        finished=original.delivery(WORK,SEED,*outputs)
        result.update(status='completed',delivery=finished)
    except Exception as exc:
        traceback.print_exc();result.update(status='stopped',reason=f'{type(exc).__name__}: {exc}')
    result['time']=base.now();base.write(WORK/'S08_SCOPE.terminal.json',result);base.event('S08_SCOPE_END',result)
    return 0 if result['status']=='completed' else 1
if __name__=='__main__':sys.exit(main())
