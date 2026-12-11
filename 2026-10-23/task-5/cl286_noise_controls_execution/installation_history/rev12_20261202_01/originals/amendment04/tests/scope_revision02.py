# -*- coding: utf-8 -*-
"""Exact function and protected-byte proof against the untouched Revision 02 baseline."""
import ast
import hashlib
import json
from pathlib import Path
from function_scope04 import functions
TASK=Path(__file__).resolve().parents[2];OLD=TASK/'amendment04_revision02_baseline';PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision02_checks'
ALLOWED={
 'cl286_controller.py':{'append_receipt':'12 task-owned pending path','durable_local_record':'12 task containment','recover_pending_append':'12 matching recovery path',
                       'inspect_journal':'13 readonly or explicit truth recovery','main':'13 preflight entry digest/readonly/finally'},
 'cl286_truth.py':{'process_identity':'14 basic identity before restricted metadata','same_process':'14 avoid command reads for basic recorded PID identity',
                   'group_present':'14 session/birth filter and explicit refusal','starter_present':'14 empty requests/UID before command',
                   'RunSession.__exit__':'16 dedicated timeout type','FileJournal.exchange':'16 raise dedicated deadline exception'},
 'cl286_preflight.py':{'run_preflight':'16 dedicated timeout type import and i classification'},
 'cl286_runtime.py':{}}
NEW={'cl286_controller.py':{'pending_directory':'12 canonical path/task-owned namespace','preflight_log_guard':'13 raw entry SHA and finally readonly comparison'},
     'cl286_truth.py':{'process_paths':'14 enumeration failure explicit','process_metadata':'14 optional reads with named PID refusal'},
     'cl286_preflight.py':{},'cl286_runtime.py':{}}
checks=[];proof={};protected={}
def sha(body):return hashlib.sha256(body).hexdigest()
def eq(name,a,b):
    checks.append(dict(case='revision02 exact scope',name=name,actual=a,expected=b,ok=a==b));assert a==b,name
for file,allowed in ALLOWED.items():
    old,new=functions(OLD/file),functions(PKG/file)
    changed={n for n in old if n in new and old[n]['sha256']!=new[n]['sha256']};added=set(new)-set(old)
    eq(file+' no deleted functions',sorted(set(old)-set(new)),[])
    eq(file+' all changes explicitly permitted',sorted(changed),sorted(allowed))
    eq(file+' new function whitelist',sorted(added),sorted(NEW[file]))
    rows=[]
    for name in sorted(new):
        status='new' if name in added else 'changed' if name in changed else 'unchanged'
        if status=='unchanged':eq(file+' byte-identical '+name,new[name]['sha256'],old[name]['sha256'])
        rows.append(dict(function=name,status=status,line=new[name]['first'],old_sha256=old.get(name,{}).get('sha256'),new_sha256=new[name]['sha256'],basis=NEW[file].get(name,allowed.get(name,'byte-identical'))))
    proof[file]=dict(old_sha256=sha((OLD/file).read_bytes()),new_sha256=sha((PKG/file).read_bytes()),changed=sorted(changed),new=sorted(added),functions=rows)
for rel in ['cl286_runtime.py','cl286_analysis.py','cl286_roles.py','cl286_constructed.py','config.json']+[p.relative_to(OLD).as_posix() for folder in ['vendor','authority'] for p in (OLD/folder).rglob('*') if p.is_file()]:
    before,after=sha((OLD/rel).read_bytes()),sha((PKG/rel).read_bytes());eq('protected entire file '+rel,after,before)
    protected[rel]=dict(before=before,after=after)
raw=(OLD/'cl286_truth.py').read_bytes();lines=raw.splitlines(keepends=True);current=(PKG/'cl286_truth.py').read_bytes()
for name,first,last,want in [('run_role numerical/access/close',613,640,'4dd473d788be3dd926e1313f476ad88e19483631c472e8d2ebd2f88801e165b4'),
                           ('authenticated reporting',913,946,'50f7c82565ee0112902c15ad1d33c273a9a9daa6a7ab7603947e875c1ae3047f')]:
    block=b''.join(lines[first-1:last]);eq(name+' baseline supplied digest',sha(block),want)
    eq(name+' retained unique exact bytes',current.count(block),1)
    pos=current.index(block);line=current[:pos].count(b'\n')+1
    protected[name]=dict(before=sha(block),after=sha(current[pos:pos+len(block)]),baseline_first=first,current_first=line,lines=last-first+1)
old_functions=functions(OLD/'cl286_preflight.py');new_functions=functions(PKG/'cl286_preflight.py')
for name in ['training_process_present','training_epoch_check']:eq('T7 unchanged '+name,new_functions[name]['sha256'],old_functions[name]['sha256'])
old=functions(OLD/'cl286_truth.py');new=functions(PKG/'cl286_truth.py')
for name in ['run_role','run_truth_stage','run_truth_stage.run','freeze_time']:eq('whole protected function '+name,new[name]['sha256'],old[name]['sha256'])
# The one new exception is a declaration only; production has exactly one raising site.
tree=ast.parse((PKG/'cl286_truth.py').read_bytes())
raises=[n.lineno for n in ast.walk(tree) if isinstance(n,ast.Raise) and isinstance(n.exc,ast.Call) and isinstance(n.exc.func,ast.Name) and n.exc.func.id=='AcknowledgementTimeout']
eq('dedicated timeout exactly one raising site',raises,[next(n.lineno for n in ast.walk(tree) if isinstance(n,ast.Raise) and isinstance(n.exc,ast.Call) and isinstance(n.exc.func,ast.Name) and n.exc.func.id=='AcknowledgementTimeout')])
exchange=new['FileJournal.exchange'];eq('dedicated raise is inside FileJournal.exchange',exchange['first']<=raises[0]<=exchange['last'],True)
(OUT/'FOUR_FILE_FUNCTION_SCOPE.json').write_bytes((json.dumps(dict(passed=True,checks=checks,exceptions=[],files=proof,protected=protected),ensure_ascii=False,indent=2)+'\n').encode())
print(len(checks),'Revision 02 exact scope assertions passed')
