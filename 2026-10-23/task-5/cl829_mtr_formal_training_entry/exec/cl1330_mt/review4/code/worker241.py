"""Private namespace entry. Success is process exit 0, never a count on stdout."""
import os,sys,stat,json
from pathlib import Path
from types import SimpleNamespace

def main():
    os.umask(0o077)
    app,cpu=Path('/app'),Path('/cpu')
    if Path(__file__)!=app/'worker241.py' or not sys.dont_write_bytecode:raise ValueError('worker')
    role,grant,source=sys.argv[1:]
    sys.path[:0]=[str(app),str(cpu)]
    from integrity import verify
    verify(app,source)
    from contract import CLOSED,START,RUN,DEVICES,SIZES,PACKAGE,grant_hash,mounts,read_only,tables
    from cpu_origin import sha,pack
    from launch_cpu import require,digest,PY,hashed
    from parent241 import schedule
    from origin241 import tables as parse
    from roles import dispatch
    import train
    from deps241 import PRED,environment
    require(Path(sys.executable)==(PRED if role=='predict' else PY) and role in ('predict','history','pair'))
    require(hashed(cpu/'PACKAGE.tsv')==PACKAGE)
    for p in (Path('/ticket'),Path('/start')):read_only(p)
    t=json.loads(Path('/ticket').read_bytes())
    raw=Path('/start').read_bytes()
    start=json.loads(raw)
    req=t['request']
    require(sha(raw)==t['start_sha'] and req==start['request'] and t['source']==source)
    require(t['role']==role and t['grant']==grant==start['grant']==grant_hash(req,t['release']))
    require(req['run']==RUN and req['start']==START and req['origin']==CLOSED and req['ego']==36854)
    require(req['role']==('pair' if role=='pair' else 'predict'))
    data=tables(cpu)
    pins,rows,_=parse(*data)
    pin,=[p for p in pins if int(p['seed'])==req['seed']]
    step,=[step for group in schedule(*data) for step in (group if isinstance(group,tuple) else (group,))
           if step.role==role and step.seed==req['seed']]
    want=mounts(role,pin,rows,t['model'])
    for _,p in want:read_only(p)
    require(Path('/out').is_dir()==(role!='history'))
    require(Path('/live').is_dir()==(role=='predict'))
    require(Path('/index').exists()==(role!='predict') and Path('/input').exists()==(role=='pair'))
    require(os.environ['CUDA_VISIBLE_DEVICES']==('0' if role=='predict' else ''))
    for p in DEVICES:require(Path(p).is_char_device()==(role=='predict'))
    require(not Path('/dev/nvidia1').exists())
    require(stat.S_ISFIFO(os.fstat(1).st_mode)==(role=='history'))
    require(stat.S_ISFIFO(os.fstat(0).st_mode)==(role=='predict'))
    att=SimpleNamespace(request=req,grant=grant,array_bytes=SIZES,
        check_namespace_and_grant=lambda job: job==step and sha(Path('/start').read_bytes())==t['start_sha'])
    modules=SimpleNamespace(train=train)
    if role=='predict':
        environment(t['model']['pyvenv_sha256'],True)
        require('snapshot' not in t and 'closure' not in t and not Path('/index').exists())
        from model241 import loader
        att.training_model_loader=loader(t,rows)
    else:
        require(sys.flags.isolated and not Path('/live').exists())
        att.snapshot_receipts=t['snapshot']
        att.origin_closure=t['closure']
        if role=='pair':
            import check_train,cl254_core
            from cl131 import cache_build
            modules.check_train,modules.K,modules.CB=check_train,cl254_core,cache_build
    result=dispatch(att,step,pin,modules,data)
    if role=='history':
        require(type(result) is int and result==req['ego'])
    else:
        require(digest(result) and hashed(Path('/out/candidate.json'))==result)

if __name__=='__main__':
    try:main()
    except BaseException:os._exit(1)
