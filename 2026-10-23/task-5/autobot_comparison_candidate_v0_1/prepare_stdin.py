"""One stdin package for both modes; no SDK import or remote action here."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from contract import CASES, approval, plan_scope

SOURCES = ('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py')
SCIENCE = ('exact_inputs.py','native_memory.py','single_directory.py','forward_capture.py','compare_worker.py',
           'autobot_read_config.json','wayformer_read_config.json','autobot_model_config.json',
           'wayformer_model_config.json','pairs.json','plan.json','CONSUMER_BINDINGS.json','COMPARISON_PLAN.json')


def bundle(root):
    texts={name:(root/name).read_bytes().decode('utf-8') for name in SOURCES}
    science={name:(root/'comparison'/name).read_bytes().decode('utf-8') for name in SCIENCE}
    return {'sources':texts,'sha256':{n:hashlib.sha256(t.encode()).hexdigest() for n,t in texts.items()},
            'science':science,'science_sha256':{n:hashlib.sha256(t.encode()).hexdigest() for n,t in science.items()}}


def payload(root,case,approval_record=None,manifest_sha=None):
    if case not in CASES and case!='REAL': raise ValueError('fixed case required')
    plan_sha=hashlib.sha256((root/'comparison/COMPARISON_PLAN.json').read_bytes()).hexdigest()
    scope=plan_scope(json.loads((root/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8')))
    authorized=approval_record is not None
    mode='real_comparison' if case=='REAL' else 'validation_v1_v8'
    if authorized: approval(approval_record,manifest_sha,mode,plan_sha,scope)
    data=bundle(root)
    data['execution_binding']={'mode':mode,'manifest_sha256':manifest_sha,'comparison_plan_sha256':plan_sha,**scope}
    header='import hashlib,json,sys,types\n'
    if not authorized: header += "raise PermissionError('candidate only: server execution not approved')\n"
    header+='B='+repr(data)+'\nORDER='+repr(SOURCES)+'\n'
    header+='''for name in ORDER:
 source=B['sources'][name]
 if hashlib.sha256(source.encode()).hexdigest()!=B['sha256'][name]: raise RuntimeError('stdin SHA mismatch')
 m=types.ModuleType(name[:-3]);m.__file__='<bound-stdin>/'+name;sys.modules[name[:-3]]=m
 exec(compile(source,m.__file__,'exec'),m.__dict__)
'''
    header+='raise SystemExit(sys.modules["remote"].remote_case(B,'+repr(case)+'))\n'
    return header.encode('utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--case',choices=CASES+('REAL',),required=True)
    sys.stdout.buffer.write(payload(Path(__file__).parent,p.parse_args().case))
