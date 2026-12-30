"""Original authorized software-only 241 transport. No stage, worker, issuer, provider or user input."""
import hashlib,os,sys
from pathlib import Path

def need(v):
    if not v:raise ValueError('install')

def install(loader,bundle):
    pin='adc7648601e8397ac477683d4d6d7d02db82b69bfdb84462b528982dec00001c'
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(hashlib.sha256(loader).hexdigest()=='89fe7038b7cb55cf1a814db2e2342f0a21cd79be00aca73f696c2416636da400')
    need(hashlib.sha256(bundle).hexdigest()==pin)
    boot={}
    exec(compile(loader,'boot_k.py','exec',dont_inherit=True),boot)
    api=boot['load'](bundle,pin)
    need(api.wf.PROGRAM=='f80860b34303f2552eb635571ea5572f0767ff441c3b258592c57395950a5525' and api.h.SHELL=='258cf76f671092cb09e5c78711db0922f92624f4e259adec06250ebccefb19b4')
    # The original cold function exclusively creates the one canonical root and children,
    # fsyncs and verifies each installed file against the same descriptor and original bytes.
    need(api.cold(bundle,pin)=='CODE_READY')
    # Flush the new root directory entries as well. No post-install query or status file.
    for p in (api.HOME,api.HOME.parent):
        fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_RDONLY)
        try:os.fsync(fd)
        finally:os.close(fd)
