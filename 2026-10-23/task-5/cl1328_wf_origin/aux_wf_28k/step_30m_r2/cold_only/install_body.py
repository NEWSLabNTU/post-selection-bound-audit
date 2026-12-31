"""Original authorized software-only 241 transport. No stage, worker, issuer, provider or user input."""
import hashlib,os,sys
from pathlib import Path

def need(v):
    if not v:raise ValueError('install')

def install(loader,bundle):
    pin='e64a1dc079263ca42e267c7dff48e9d0326511687cc2b994e7606aa83fd585e4'
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(hashlib.sha256(loader).hexdigest()=='89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400')
    need(hashlib.sha256(bundle).hexdigest()==pin)
    boot={}
    exec(compile(loader,'boot_k.py','exec',dont_inherit=True),boot)
    api=boot['load'](bundle,pin)
    need(api.wf.PROGRAM=='94f29065cb64936cd46ae3ecfb1b30fa2ecbec684f6aa31689749ad62fe02809' and api.h.SHELL=='eef53680035745683ffc042a6f2dbf327fb6d97d2d7aa89530b18bae27461f46')
    # The cold function uses the original root and children, creates three new files,
    # fsyncs and verifies each installed file against the same descriptor and original bytes.
    need(api.cold(bundle,pin)=='CODE_READY')
    # Flush the original directory entries as well. No post-install query or status file.
    for p in (api.HOME,api.HOME.parent):
        fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_RDONLY)
        try:os.fsync(fd)
        finally:os.close(fd)
