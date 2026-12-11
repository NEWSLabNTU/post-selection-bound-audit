"""Pure local packaging. No subprocess/network/Linux actions."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from contract import CASES, approval

SOURCES = ('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py')


def bundle(root):
    texts={name:(root/name).read_bytes().decode('utf-8') for name in SOURCES}
    return {'sources':texts,'sha256':{n:hashlib.sha256(t.encode()).hexdigest() for n,t in texts.items()}}


def payload(root,case,approval_record=None,manifest_sha=None):
    if case not in CASES:raise ValueError('fixed case required')
    authorized = approval_record is not None
    if authorized:approval(approval_record,manifest_sha,'validation_v1_v8')
    data=bundle(root)
    header='import hashlib,json,sys,types\n'
    if not authorized:header += "raise PermissionError('candidate only: server execution not approved')\n"
    header+='B='+repr(data)+'\n'
    header+='ORDER='+repr(SOURCES)+'\n'
    header+='''for name in ORDER:
 source=B['sources'][name]
 if hashlib.sha256(source.encode()).hexdigest()!=B['sha256'][name]:raise RuntimeError('stdin SHA mismatch')
 m=types.ModuleType(name[:-3]);m.__file__='<bound-stdin>/'+name;sys.modules[name[:-3]]=m
 exec(compile(source,m.__file__,'exec'),m.__dict__)
'''
    header+='raise SystemExit(sys.modules["remote"].remote_case(B,'+repr(case)+'))\n'
    return header.encode()


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--case',choices=CASES,required=True)
    args=parser.parse_args()
    sys.stdout.buffer.write(payload(Path(__file__).parent,args.case))


if __name__=='__main__':main()
