"""Build a non-deployable source diff. Parse syntax only. No target module import or IO."""
from pathlib import Path
import sys,ast,difflib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
out=D/'wf142'
base=identify('F31').parents[1]
files={k:identify(k).relative_to(base).as_posix() for k in 'F31 F32 F33 F34 F35 F36 F37'.split()}
files['F48']='apply/bridge.py'
src={k:identify(k).read_text(encoding='utf-8') for k in files}
dest=src.copy()
def change(k,old,new):
    assert dest[k].count(old)==1,(k,old)
    dest[k]=dest[k].replace(old,new)
change('F31','Revision 1.','CL1301 handoff draft. Control protocol stays at revision 1.')
change('F31',"need(report['protocol'] == '04r5-r1'", "need('fixed_permutation_hold' not in report and report['protocol'] == '04r5-r1'")
dest['F31']+='''
def require04(header):
    # A historical boolean is never an alternative or a default.
    need(header.get('control_protocol') == '04r5-r1' and
         'fixed_permutation_hold' not in header, 'missing or ambiguous protocol')


def recheck04(directory, index_sha, role, cache, cache_sha, spec, *, expected_model=None, tool=None):
    """Re-open metadata and control evidence only. Do not reload prediction shards."""
    from wfledger.ledger import Ledger, code_sha256
    ledger = Ledger(directory, index_sha)
    h = ledger.header
    require04(h)
    need(h['packing'] == role and h['cache_sha256'] == cache_sha and
         h['controls_sha256'] == spec['sha256'] and h['code_sha256'] == code_sha256(),
         'packing, code, cache or control mismatch')
    if expected_model is not None:
        need(h['model'] == expected_model, 'model')
    if tool is not None:
        need(h['stage_b_tool_sha256'] == tool, 'tool')
    index = load_cache_index(cache, cache_sha)
    rows = index['windows']
    need(len(ledger.windows) == len(rows), 'coverage')
    for a,b in zip(ledger.windows,rows):
        need(all(a[k] == b[k] for k in ('key','window_id','slot_ids','candidate_ids','vehicle_day')),
             'window identity/order')
    pre = spec['input_preflight']
    need(json_verified(pre['path'],pre['sha256'])['bindings'] == index['bindings'], 'cache source')
    raw,_ = read04(spec,cache_sha,h['model'],control_windows(spec,rows))
    need(h['control_record_utf8'] == raw, 'embedded control')
    return ledger
'''
change('F35',"    json_new(dest / 'HEADER.json', header)",'''    if 'control_protocol' in extra:
        from control04 import require04
        require04(header)
    json_new(dest / 'HEADER.json', header)''')
change('F37',"def ledger_ref(work, role, control, expected_sha):",'''def ledger_ref(work, role, control, expected_sha, inputs):
    from control04 import require04, recheck04''')
change('F37',"    header = read(directory / 'HEADER.json')","    header = read(directory / 'HEADER.json')\n    require04(header)")
change('F37',"    stats = read(work / (role + '.gpu.json'))",'''    reopened = recheck04(directory, index['sha256'], role, FULL_CACHE / 'receive', CACHE_SHA,
                         dict(**control, input_preflight=inputs), expected_model=header['model'])
    if reopened.header != header or sum(len(w['actions']) for w in reopened.windows) != COUNT:
        raise ValueError('ledger metadata mismatch')
    stats = read(work / (role + '.gpu.json'))''')
for role in ("'formal'","'certificate'","op"):
    change('F37',f'ledger_ref(work, {role}, control, expected_sha)',f'ledger_ref(work, {role}, control, expected_sha, inputs)')
change('F37',"        if approved['status'] != 'completed':",'''        from control04 import require04
        require04(approved)
        if (approved['status'] != 'completed' or approved['seed'] != seed
                or approved['op'] != 'model_check' or approved['rc'] != 0):''')
change('F37',"        request['controls'] = dict(**control, input_preflight=inputs)",'''        if control != approved['output'] or verify_control(control, inputs, expected_sha) != 'pass':
            raise ValueError('missing bound model_check')
        request['controls'] = dict(**control, input_preflight=inputs)''')
change('F34',"    if op == 'transfer':",'''    # This independent reader is full-only for these downstream operations.
    # The original rehearsal reader stays in its own historical tree.
    if op in ('certificate','compare','access_check'):
        from control04 import recheck04
        for role in (('formal',) if op == 'certificate' else ('formal','certificate')):
            ref = request[role]
            recheck04(ref['directory'],ref['sha256'],role,cache,cache_sha,request['controls'],tool=code_sha)
    if op == 'transfer':''')
dest['F33']+='''
def recheck_projection(ctx, prior):
    """Only previously authorised metadata. No H5, conversion, shards or model load."""
    from wfledger.history import load_cache_index
    from prechecks_r2 import registered_id, speed_rows
    p=prior['project']
    root=ctx.root
    comp=prior['compare']
    require(p['comparison']==comp['comparison']==ctx.bound(root/'comparison.json'))
    checks=ctx.read(p['comparison'])['checks']
    require(checks['pass'] is True and checks['bits_checked']==30*comp['windows'])
    require(p['common']==ctx.bound(root/'common_windows.json') and p['preflight']==ctx.bound(root/'inputs.json'))
    keys=ctx.read(p['common'])
    require(len(keys)==p['windows']==comp['windows'])
    cache=root/'cache'
    require(ctx.bound(cache/'INDEX.json')['sha256']==p['cache_sha256'])
    idx=load_cache_index(cache,p['cache_sha256'])
    rows=idx['windows']
    require(keys==[r['key'] for r in rows])
    proof=ctx.bound(root/'projection_inputs.json')
    meta=ctx.read(proof)
    require(meta['program']==ctx.config['sources'] and meta['product']==prior['build']
            and meta['comparison']==p['comparison'])
    require(idx['bindings']['window_manifest_sha256']==p['common']['sha256']
            and idx['bindings']['projection_sha256']==proof['sha256']
            and idx['bindings']['h5_sha256']==prior['build']['h5']['sha256'])
    pre=ctx.read(p['preflight'])
    require(pre['checks']=='pass' and pre['scope']=='full' and pre['bindings']==idx['bindings']
            and pre['cache_sha256']==p['cache_sha256'] and pre['origin']=='wf1206 protected projection')
    for stem,key in [('SPEED_WINDOWS','speed_sha256'),('B10_ORDERS','orders_sha256')]:
        require(ctx.bound(root/(stem+'.json'))['sha256']==pre[key])
    speed=ctx.output(root/'SPEED_WINDOWS.json')
    require(len(speed)==100 and speed==speed_rows([dict(id=registered_id(r['key']),L=len(r['candidate_ids'])) for r in rows]))
    return p


def recheck_seed(ctx,seed,p,result):
    from control04 import recheck04
    from wfledger.storage import canonical,digest
    tag='s'+str(seed)
    out=ctx.root/tag
    launch,ck,conf=LOCKS[seed]
    models=ctx.read(ctx.config['models'])
    require(models['launch'][str(seed)]['sha256']==launch)
    if seed==20261008:require(str(seed) not in models['checkpoints'] and models['terminal08'])
    expected=dict(checkpoint_sha256=ck,config_sha256=conf,source_sha256=SOURCE,epoch=150,
                  model='Wayformer',torch='2.11.0+cu128',device='cuda:0',deterministic=True,precision='float32/highest')
    require(result['seed']==seed and result['gpu']==GPU and result['model']==expected)
    for k in ('common','cache_sha256','windows','actions'):require(result[k]==p[k])
    for k,stem in [('index','INDEX'),('header','HEADER'),('completion','COMPLETE')]:
        require(result[k]==ctx.bound(out/(stem+'.json')))
    spec=dict(ctx.bound(ctx.root/(tag+'.controls.json')),input_preflight=p['preflight'])
    require(result['controls']==spec)
    ctx.read(spec)
    index=ctx.read(result['index'])
    header=ctx.read(result['header'])
    require(index['header_sha256']==result['header']['sha256'])
    sha=result['index']['sha256']
    require(ctx.read(result['completion'])==dict(ledger_sha256=sha,windows=p['windows'],actions=p['actions']))
    obj=recheck04(out,sha,'formal',ctx.root/'cache',p['cache_sha256'],spec,
                  expected_model=expected,tool=digest(canonical(ctx.config['sources'])))
    require(obj.index==index and obj.header==header and len(obj.windows)==p['windows']
            and sum(len(w['actions']) for w in obj.windows)==p['actions'])
    return obj
'''
change('F33',"    return dict(seed=seed,cache_sha256=sha","    result=dict(seed=seed,cache_sha256=sha")
change('F33',"controls=spec,actions=actions,windows=len(common))","controls=spec,actions=actions,windows=len(common))\n    recheck_seed(ctx,seed,projection,result)\n    return result")
change('F32','def run(stage,inventory_sha,permit_sha):','''def check_chain(ctx,names):
    pins=ctx.permit['prior']
    inv=ctx.permit['inventory_sha256']
    item=ctx.permit['item13_sha256']
    need(set(pins)==set(names))
    prior={}
    for name in names:
        prev=load(verified(ROOT/(name+'.done.json'),pins[name]))
        need(not os.path.lexists(ROOT/(name+'.stop.json')))
        need(prev['phase']==name and prev['inventory']==inv and prev['status']=='PASS' and prev['item13']==item)
        old=load(verified(ROOT/'authority'/(name+'.json'),prev['permit']))
        need(old['scope']=='Wayformer-nuPlan-7b' and old['phase']==name and old['attempt']==1
             and old['owner'] and old['signed_at'] and old['truth_join'] is False and old['item13_sha256']==item
             and old['inventory_sha256']==inv and old['prior']=={k:pins[k] for k in prior})
        if name in ORDER[2:]:need(old['accepted_comparison']==prior['compare']['comparison']['sha256'])
        access=ctx.output(ROOT/(name+'.access.json'))
        need(access==dict(inventory=inv,permit=prev['permit'],phase=name))
        prior[name]=prev['private']
    return prior


def reopen(ctx,prior):
    from forward142 import recheck_projection,recheck_seed
    p=recheck_projection(ctx,prior)
    return {int(name[1:]):recheck_seed(ctx,int(name[1:]),p,prior[name]) for name in ORDER[3:] if name in prior}


def verified_for_apply(ctx,seed):
    """Library boundary. Caller owns external signature checks, record and lifetime lock."""
    a=ctx.permit
    need(ctx.root==ROOT and a['phase']=='apply' and a['scope']=='Wayformer-nuPlan-7b'
         and a['truth_join'] is False and a['owner'] and a['signed_at'] and a['attempt']==1)
    verified(ROOT/'authority/item13.md',a['item13_sha256'])
    need(load(verified(ROOT/'inventory.json',a['inventory_sha256']))==ctx.config)
    for rel,h in ctx.config['sources'].items():
        need(HERE in (HERE/rel).parents)
        verified(HERE/rel,h)
    prior=check_chain(ctx,ORDER)
    need(a['accepted_comparison']==prior['compare']['comparison']['sha256'])
    return reopen(ctx,prior)[seed]


def run(stage,inventory_sha,permit_sha):''')
start=dest['F32'].index('    prior={}',dest['F32'].index('def run(stage'))
end=dest['F32'].index('    if stage in ORDER[2:]',start)
change('F32',dest['F32'][start:end],"    prior=check_chain(ctx,ORDER[:ORDER.index(stage)])\n")
change('F32','        from forward142 import forward','        reopen(ctx,prior)\n        from forward142 import forward')
change('F48','def apply_private(batch,windows,ledger,blob,receipt):','''def apply_private(batch,windows,ledger,blob,receipt,*,handoff_ctx):
    # Only the independently bound application context may provide all six done pins.
    from phase import verified_for_apply
    checked=verified_for_apply(handoff_ctx,receipt['system'])
    need(ledger.sha256==checked.sha256 and ledger.directory==checked.directory)
    ledger=checked''')
manifest=[['source','origin','before','draft','after','status','syntax_only']]
diff=[]
positions=[['file','function','first','last','kind']]
for k,path in files.items():
    tree=ast.parse(dest[k],path)
    for node in tree.body:
        if isinstance(node,(ast.FunctionDef,ast.ClassDef)):
            positions.append([path,node.name,node.lineno,node.end_lineno,'AST, no execution'])
    p=out/'r2'/path
    p.parent.mkdir(exist_ok=True,parents=True)
    with p.open('xb') as f:f.write(dest[k].encode() if src[k]!=dest[k] else identify(k).read_bytes())
    delta=list(difflib.unified_diff(src[k].splitlines(True),dest[k].splitlines(True),'a/'+path,'b/'+path,n=3))
    diff.extend(delta)
    manifest.append([k,str(identify(k)),sha(identify(k)),path,sha(p),'amended' if delta else 'unchanged','parsed'])
    print(path,len(delta),sha(p))
with (out/'CHANGES.diff').open('x',encoding='utf-8',newline='\n') as f:f.writelines(diff)
write_table('wf142/FILES.tsv',manifest)
write_table('wf142/STATIC.tsv',positions)
