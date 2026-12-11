"""Exercise both generations of the production nested run() and FileJournal directly."""
import ast
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
from types import SimpleNamespace
import uuid

def production(source):
    namespace = dict(globals(), datetime=datetime.datetime)
    for file, names in {
        'cl286_runtime.py': {'load', 'checked', 'digest', 'now'},
        'cl286_truth.py': {'document_bytes', 'atomic_record', 'atomic_bytes', 'FileJournal',
                           'recover_role_result', 'validate_ack', 'verify_products'},
    }.items():
        tree = ast.parse((source / file).read_bytes())
        keep = [f for f in tree.body if getattr(f, 'name', '') in names]
        assert {f.name for f in keep} == names
        if file == 'cl286_truth.py':
            run, = [f for f in ast.walk(tree) if isinstance(f, ast.FunctionDef) and f.name == 'run'
                    and any(isinstance(n, ast.Nonlocal) and 'stage' in n.names for n in f.body)]
            factory = ast.parse('def make_run():\n    stage = None\n    return run\n').body[0]
            factory.body.insert(1, run)
            keep.append(factory)
        tree.body = keep
        exec(compile(ast.fix_missing_locations(tree), str(source / file), 'exec'), namespace)
    return namespace

def observe(label, actual, expected):
    print(json.dumps(dict(check=label, observed=actual, expected=expected)),flush=True)
    assert actual == expected, label

def verify_exit_evidence(ns, root, code):
    receipt=ns['load'](root/'A1.actual.json')
    if (receipt['role'],receipt['status'],receipt.get('child_exitcode')) != ('A1','completed',code):
        raise ValueError('missing or wrong durable A1 exit evidence')

def exercise(source, root, revision, code):
    root.mkdir()
    root=root.resolve()
    ns=production(source)
    atomic,docs=ns['atomic_record'],ns['document_bytes']
    auth=('freeze','1'*64,'binding','2'*64)
    identity=dict(run_id='fixture',freeze_sha256=auth[1],bindings_sha256=auth[3],mode='truth')
    token=hashlib.sha256(docs(dict(directory=str(root),freeze=auth[1],binding=auth[3]))).hexdigest()
    data=root/'data'
    result_file=data/'continuation'/token/'A1.result.json'
    h=atomic(result_file,dict(schema=1,role='A1',is_none=True,rows=[]))
    atomic(root/'A1.result.json',dict(path=str(result_file),sha256=h,role='A1',freeze_sha256=auth[1],bindings_sha256=auth[3]))
    receipt=dict(role='A1',seed=7,epsilon=None,status='completed',opens=1,freeze_sha256=auth[1],source_sha256=auth[3],resume_result_sha256=h)
    published=dict(receipt)
    if code: published['child_exitcode']=code
    calls=[]
    def worker(*args):
        calls.append(args[2])
        atomic(root/'A1.actual.json',receipt)
        return dict(published),None
    def journal():
        return ns['FileJournal'](SimpleNamespace(directory=root,identity=identity,
             transport=dict(ack_wait_hours=1,poll_seconds=0.01),error=None))
    first=journal()
    sequence = first.sequence('A1')
    stem = '%03d_A1' % sequence
    fixture_ack=dict(role='A1',after_sha256='4'*64)
    atomic(first.directory/(stem+'.ack.json'),dict(identity,sequence=sequence,role='A1',
           payload_sha256=hashlib.sha256(docs(published)).hexdigest(),acknowledgement=fixture_ack))
    ns.update(cfg=dict(free_bytes=0,paths=dict(data=str(data))),identity=identity,auth_args=auth,
        create_roles=None,run_dir=root,sys_path_baseline=list(sys.path),worker=worker,
        receipts=[],by_role={},journal=first,continuing=False)
    ns['make_run']()('A1',7)
    envelope=first.directory/(stem+'.receipt.json')
    before=envelope.read_bytes()
    observe('first publication',ns['load'](envelope)['payload'],published)
    ns.update(continuing=True,journal=journal(),by_role={},receipts=[])
    message=None
    try:
        ns['make_run']()('A1',7)
    except ValueError as error:
        message=str(error)
    observe('second exchange disposition',message,'receipt differs from persisted receipt' if revision==10 and code else None)
    observe('worker calls across generations',calls,['A1'])
    observe('durable envelope byte-identical',envelope.read_bytes()==before,True)
    actual=root/'A1.actual.json'
    if code==0: observe('normal exit actual bytes identical to child output',actual.read_bytes()==docs(receipt),True)
    if revision==11 and code:
        verify_exit_evidence(ns,root,code)
        clean=ns['load'](actual);del clean['child_exitcode'];atomic(actual,clean,replace=True)
        try:
            verify_exit_evidence(ns,root,code)
        except ValueError as error:
            observed=str(error)
        else:
            observed='incorrectly accepted'
        observe('removed evidence negative',observed,'missing or wrong durable A1 exit evidence')

if __name__=='__main__':
    old,new,out=map(Path,sys.argv[1:])
    for rev,root in ((10,old),(11,new)):
        for rc in (1,0):
            print('revision',rev,'exit',rc,flush=True)
            exercise(root,out/('rev%d_exit%d'%(rev,rc)),rev,rc)
