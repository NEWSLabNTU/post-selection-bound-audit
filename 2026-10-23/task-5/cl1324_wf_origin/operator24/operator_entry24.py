"""Load by reviewed hash into the existing original 241 operator process.
The owner of that process retains its original authenticated scheduling event.
This module performs no IO on import. No alternate entry or persistent service."""
import hashlib,os,sys,types
from pathlib import Path

PARENT='022f539a4b025db049f9799b3591869c4ae0114a54250e447126664be54ec7d1'
EVENT='a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b'

def serve_once(approved_main_sha,parent_bytes,event_bytes,await_original):
    """Call once in the real operator __main__. The sole external function
    submits the physical registration for independent binding and blocks on
    the existing trusted release, without consuming a GPU while it waits.
    Its return must be (registration, external decision pin, decision bytes,
    originals dict). The calling operator must retain its real scheduling
    exclusion through successful return and preserve ambiguity on failure."""
    if (type(parent_bytes) is not bytes or type(event_bytes) is not bytes or
        hashlib.sha256(parent_bytes).hexdigest()!=PARENT or
        hashlib.sha256(event_bytes).hexdigest()!=EVENT or not callable(await_original)):
        raise RuntimeError('source hold')
    module=types.ModuleType('_original_operator_o')
    exec(compile(parent_bytes,'wf_parent24.py','exec',dont_inherit=True),vars(module))
    current=os.getpid()
    stream=module.persist(approved_main_sha,event_bytes)
    reg=next(stream)
    packet=await_original(reg)
    if current!=os.getpid():raise RuntimeError('parent hold')
    try:
        stream.send(packet)
    except StopIteration as stop:
        result=stop.value
        if type(result) is dict and set(result)=={'received','handover'}:
            return result
    raise RuntimeError('preserve number')
