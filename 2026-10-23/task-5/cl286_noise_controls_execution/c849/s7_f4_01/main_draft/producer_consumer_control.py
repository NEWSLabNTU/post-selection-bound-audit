"""Exercise the deployed S7 case publisher and both deployed identity predicates locally."""
import argparse
import base64
from copy import deepcopy
from hashlib import sha256
import importlib.util
import io
import json
from pathlib import Path
import sys
import tarfile


def module(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    result=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def matches(label,observed,expected):
    print(json.dumps(dict(check=label,observed=observed,expected=expected)),flush=True)
    if observed!=expected:
        raise AssertionError(label)


def verdict(function):
    try:
        function()
    except (ValueError,KeyError) as exc:
        return "reject",str(exc)
    return "accept",None


def run(bundle,predicate,output):
    output.mkdir()
    case=output/'cases'/'F4main'
    case.mkdir(parents=True)
    sys.path.insert(0,str(bundle))
    try:
        publisher=module(bundle/'case_archive.py','s7_case_archive')
        matches('publisher utility import',str(Path(sys.modules['p14_common'].__file__).resolve()),
                str(bundle/'p14_common.py'))
    finally:
        sys.path.pop(0)
    roles=module(predicate,'s7_role_predicates')
    cfg=dict(purpose='isolated local package-contract control',launch=dict(work=str(case)),dependencies={},documents={})
    import contextlib
    with (output/'publish.stdout').open('x',encoding='utf-8') as stream, contextlib.redirect_stdout(stream):
        produced=publisher.publish(case,bundle/'revision12',cfg,{},'revision12',bundle)
    received=json.loads((case/'PREPARED.json').read_bytes())
    matches('actual published identity vs readback',{k:v for k,v in produced.items() if k!='archive_base64'},received)
    archive=base64.b64decode(produced['archive_base64'],validate=True)
    matches('actual transport archive digest',sha256(archive).hexdigest(),received['archive_sha256'])
    files={}
    with tarfile.open(fileobj=io.BytesIO(archive),mode='r:') as stream:
        for entry in stream:
            if not entry.isfile() or entry.name in files:
                raise ValueError('duplicate or non-file member')
            files[entry.name]=sha256(stream.extractfile(entry).read()).hexdigest()
    matches('actual transport archive members',files,received['members'])
    check=module(case/'check_main.py','s7_deployed_main_predicates')
    matches('check_main deployed file',sha256((case/'check_main.py').read_bytes()).hexdigest(),
            sha256((bundle/'check_main.py').read_bytes()).hexdigest())
    source={name:sha256((case/'amendment04'/name).read_bytes()).hexdigest()
            for name in ('cl286_truth.py','cl286_runtime.py','manifest.json')}
    def role_check(info):
        result=roles.prepared_sources('F4main',source,info)
        if not isinstance(result,dict) or not result or not all(result.values()):
            raise ValueError('prepared sources')
    for name,edit,expected in (
        ('original',None,('accept','accept')),
        ('missing member',('amendment04/cl286_truth.py',None),('reject','reject')),
        ('wrong source',('amendment04/cl286_runtime.py','wrong'),('reject','reject')),
        ('wrong manifest',('amendment04/manifest.json','wrong'),('reject','reject'))):
        record=deepcopy(received)
        if edit:
            key,change=edit
            if change is None:
                del record['members'][key]
            else:
                value=record['members'][key]
                record['members'][key]=('0' if value[0]!='0' else '1')+value[1:]
        observed=[verdict(lambda:role_check(record)),verdict(lambda:check.verify_prepared(case,record))]
        print(json.dumps(dict(case=name,full_disposition=observed)),flush=True)
        matches(name+' role and main predicates',[status for status,_ in observed],list(expected))


if __name__=='__main__':
    args=argparse.ArgumentParser()
    for field in ('bundle','role-predicate','output'):
        args.add_argument('--'+field,type=Path,required=True)
    parsed=args.parse_args()
    run(parsed.bundle.resolve(strict=True),parsed.role_predicate.resolve(strict=True),parsed.output.resolve())
