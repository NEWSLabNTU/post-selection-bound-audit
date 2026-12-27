"""PC only. Check the hook signatures and frozen files. Never invoke a stage."""
from pathlib import Path
from types import SimpleNamespace as NS
import hashlib,json,ast,sys
P=Path(__file__).resolve().parent
R=P.parent/'first22_r3'
def need(x):
    if not x:raise ValueError('static mismatch')
def read(name,h):
    b=(R/name).read_bytes()
    need(hashlib.sha256(b).hexdigest()==h)
    return b
def dump(b):return hashlib.sha256(b).hexdigest()
src=(P/'first_service241.py').read_bytes()
mod={'__name__':'pc_fixture'}
exec(compile(src,'first_service241.py','exec'),mod)
b=read('trust241.py',mod['ENTRY'])
calls={n.func.attr:len(n.args) for n in ast.walk(ast.parse(b)) if isinstance(n,ast.Call)
       and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='service'}
need(calls=={'verified_first_for_this_process':0,'commit_private':3})
need(dump((P/'HISTORY.json').read_bytes())==mod['HISTORY'])
recipe=json.loads(read('RECIPE.json','e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0'))
env=json.loads(read('environment.json',recipe['environment']['sha256']))
w=recipe['writer_static']
files={r['path']:r['sha256'] for r in env['runtime_files']}
e={w['e_dir']+'/'+n:h for n,h in w['e_sha256'].items()}
need(len(files)==len(env['runtime_files'])==796 and len(e)==7 and all(files[n]==h for n,h in e.items()))
need(env['count']==166 and env['recordset'].encode() in b and w['limit_bytes'] is None)
need(recipe['state']=='UNBOUND' and recipe['root']==str(mod['ROOT']).replace('\\','/') and w['batch_id']==mod['BATCH'])
# Only the new wrapper, using fabricated parent and directory identities.
pin=dump(b'synthetic')
def test(stage,fault):
    stack=[]
    def folder(p):
        return dict(st_dev=2065,st_ino=1 if p==mod['ROOT'] else 2)
    mod['folder_id']=folder
    def prior(**kw):
        need(kw['root_identity']!=kw['custody_identity'])
        return NS(exit_code=0,no_stop=True,precheck_before_authorization=True,exclusive_continuity=fault!='root',
             members=33 if fault=='count' else 34,owner_decision=mod['ITEM13'],
             root_absence_proof=pin if fault=='absence' else mod['ABSENCE'],
             custody_permit=pin,custody_spend=pin,custody_seal=pin,custody_completion=pin,custody_exit=pin)
    def consume(**kw):
        stack.append(1)
        grant=dict(phase=stage,root=str(mod['ROOT']),attempt=1,truth_join=False,entry_sha256=mod['ENTRY'],
            item13_sha256=pin if fault=='decision' else mod['ITEM13'],inventory=pin,permit=pin,review_sha256=pin,
            log_sha256=pin,required_free_bytes=1,required_inodes=1,s05_limit_bytes=0 if fault=='limit' else 1)
        if stage=='compare':grant['build_done_sha256']=pin
        return NS(grant=grant,consumption_sha256=pin,build_done=pin if stage=='compare' else None)
    s=mod['First241'](NS(verified_prior_custody=prior,verify_and_consume_first=consume,
                          retain_pending_once=lambda **k:fault!='commit'))
    try:
        s.verified_first_for_this_process()
        if fault=='repeat':s.verified_first_for_this_process()
        s.commit_private(stage,pin,pin)
    except ValueError:
        need(fault and s.state=='hold' and len(stack)==(0 if fault in ('root','count','absence') else 1))
    else:need(not fault and s.state=='pending_exit' and len(stack)==1)
for stage in ('build','compare'):
    for fault in ('','root','count','absence','decision','limit','repeat','commit'):test(stage,fault)
print(json.dumps(dict(adapter=dump(src),hooks=calls,expected_e=e,environment_count=len(files),
      simulated_admissions=2,simulated_refusals=14,stage_invoked=False,site_verified=False),indent=2,sort_keys=True))
