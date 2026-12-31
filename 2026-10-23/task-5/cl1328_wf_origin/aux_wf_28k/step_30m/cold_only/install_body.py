"""Original authorized software-only 241 transport. No stage, worker, issuer, provider or user input."""
import hashlib,os,sys
from pathlib import Path

def need(v):
    if not v:raise ValueError('install')

def install(loader,bundle):
    pin='690cc81e6d1e3f7ec420610f79880e0ff35df8e496a3949608aa9db2ab62f56a'
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(hashlib.sha256(loader).hexdigest()=='89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400')
    need(hashlib.sha256(bundle).hexdigest()==pin)
    boot={}
    exec(compile(loader,'boot_k.py','exec',dont_inherit=True),boot)
    api=boot['load'](bundle,pin)
    need(api.wf.PROGRAM=='90071a723cc0c28c724dab68e531aba22b1c3ad892c8a41c4ce01bc424de8d95' and api.h.SHELL=='8314731e6a7523d5c4982f7eb6c492145752776a1fb795f41e5b75cc1d493a1e')
    # The original cold function exclusively creates the one canonical root and children,
    # fsyncs and verifies each installed file against the same descriptor and original bytes.
    need(api.cold(bundle,pin)=='CODE_READY')
    # Flush the new root directory entries as well. No post-install query or status file.
    for p in (api.HOME,api.HOME.parent):
        fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_RDONLY)
        try:os.fsync(fd)
        finally:os.close(fd)
