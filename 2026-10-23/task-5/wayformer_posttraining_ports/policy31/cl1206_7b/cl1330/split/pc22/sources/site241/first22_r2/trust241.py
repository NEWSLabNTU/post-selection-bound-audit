"""241 private child only. No CLI, credentials or signature verification fallback.
The existing isolated parent authenticates this exact module, the phase delta, the
installed tree, budgets, owner order and stage ticket; retains the actual child exit.
Never import user-supplied code from an inventory before its independent verification.
"""
import hashlib,importlib.util,os,platform,re,resource,socket,stat,sys
from pathlib import Path
ROOT=Path('/home/thsxw/wf_nuplan_7b_241_a01')
INDEX='f0b3c3104d35562a306a6e0efb1c874ee8cdafef2bfe2cf677f1c86d1f80b13d'
def need(ok):
    if not ok:raise ValueError('241 first-stage binding refused')
def token(h):
    need(type(h) is str and re.fullmatch('[0-9a-f]{64}',h))
    return h
def pin(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1)
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==token(h))
    return b
def tree(root,grant):
    for p in (root,root/'authority'):
        st=p.lstat()
        need(p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and
             stat.S_IMODE(st.st_mode)==0o700 and st.st_uid==1000090)
    index=pin(root/'COLD.tsv',INDEX).decode('ascii').splitlines()
    table={}
    for line in index:
        digest,name=line.split('\t')
        need(name not in table and name.split('/')[0] in ('code','config','writer'))
        table[name]=token(digest)
    need(len(table)==64)
    for name,digest in table.items():pin(root/name,digest)
    return table

def packages():
    import json,importlib.metadata as md
    prefix=Path(sys.executable).parent.parent
    lib=prefix/'lib/python3.10/site-packages'
    rows=[]
    for dist in sorted(md.distributions(path=[str(lib)]),key=lambda x:str(x._path)):
        record=dist._path/'RECORD'
        need(dist._path.resolve().is_relative_to(prefix) and record.resolve().is_relative_to(prefix))
        rows.append([dist.metadata['Name'],dist.version,
                     hashlib.sha256(record.read_bytes()).hexdigest() if record.is_file() else None])
    h=hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    need(len(rows)==166 and h=='65c7f1c18504423c668ff612735a707b0d57ee0deb9633a49eee3cd58e6f8cbf')
def invoke(service):
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode and os.environ.get('TMUX'))
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241'
         and platform.machine()=='x86_64' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    # Administrative parent consumes exactly one current authorization, never issues it.
    g=service.verified_first_for_this_process()
    stage=g['phase']
    need(stage in ('build','compare') and g['root']==str(ROOT) and g['attempt']==1
         and g['truth_join'] is False and g['owner'] and g['signed_at'])
    for k in ('item13_sha256','inventory','permit','entry_sha256','review_sha256','log_sha256'):token(g[k])
    pin(Path(__file__).resolve(),g['entry_sha256'])
    assets=tree(ROOT,g)
    recipe_bytes=pin(ROOT/'RECIPE.json','096afd7b83848b9dc05cfa5ab77a1ced3d251fe9f2c5c245cb6744b5b9df7dae')
    import json
    recipe=json.loads(recipe_bytes)
    need(sys.executable==recipe['python'])
    packages()
    p=ROOT/'code/phase.py'
    spec=importlib.util.spec_from_file_location('phase',p)
    phase=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(phase)
    need(phase.ROOT==ROOT and not phase.STARTED)
    read=lambda p,h:phase.load(phase.verified(p,token(h)))
    pin(ROOT/'authority/item13.md',g['item13_sha256'])
    permit=read(ROOT/'authority'/(stage+'.json'),g['permit'])
    cfg=read(ROOT/'inventory.json',g['inventory'])['241']
    prior={} if stage=='build' else {'build':token(g['build_done_sha256'])}
    need(permit['prior']==prior and permit['owner']==g['owner'] and permit['signed_at']==g['signed_at']
         and permit['item13_sha256']==g['item13_sha256'] and permit['phase']==stage)
    need(cfg['sources']=={n[5:]:h for n,h in assets.items() if n.startswith('code/')})
    for key,v in recipe.items():
        if key not in ('state','peer','models','accepted_storage_contract','writer_static'):
            need(cfg[key]==v)
    need(all(cfg['peer'][key]==recipe['peer'][key] for key in ('host','mig_uuid')))
    w=cfg['writer_static']
    need(w==dict(recipe['writer_static'],limit_bytes=g['s05_limit_bytes']))
    bound=[cfg[k] for k in ('writer','grid','anchor_grid','grouping_proof','environment')]
    bound.extend(w[k] for k in ('guard','wf_entry','wf_native','read_config','provenance_base_dataset'))
    need(len(bound)==10 and {x['path']:x['sha256'] for x in bound}==
         {str(ROOT/n):h for n,h in assets.items() if not n.startswith('code/')})
    need(cfg['state']=='BOUND' and cfg['accepted_storage_contract']=='owner-approved-s05-accounting')
    need(type(w['limit_bytes']) is int and w['limit_bytes']==g['s05_limit_bytes']>0)
    need(cfg['selected_csv']==g['selected_csv'] and cfg['input_roots']==g['input_roots'])
    need(permit['required_free_bytes']==g['required_free_bytes']>0 and
         permit['required_inodes']==g['required_inodes']>0)
    # No scope for a preliminary CSV, protected file or directory probe.
    try:
        phase.run(stage,g['inventory'],g['permit'])
        need(phase.STARTED and not os.path.lexists(ROOT/(stage+'.stop.json')))
        done=ROOT/(stage+'.done.json')
        obj=phase.load(done)
        need(obj['phase']==stage and obj['status']=='PASS' and obj['permit']==g['permit']
             and obj['inventory']==g['inventory'] and obj['item13']==g['item13_sha256'])
        service.commit_private(stage,phase.digest(ROOT/(stage+'.access.json')),phase.digest(done))
    except BaseException:
        if phase.STARTED:phase.new(ROOT/(stage+'.stop.json'),dict(status='STOP',phase=stage))
        raise
def run_once(service):
    try:invoke(service)
    except BaseException:raise SystemExit(2) from None
    raise SystemExit(0)
