"""Dormant T1 binding, CL1329 candidate of Research 11 derived from entry24.py (not reviewed).
 Original operator authenticates this file, layout, code
and fresh T1 authority before loading. No CLI, source, grant or journal here.
Use an isolated T1 process, root and nested cl1257_main on the approved path.
LAYOUT is a cross-site inventory, not a request to stage all files on 118.
"""
from pathlib import Path
from hashlib import sha256
from inspect import signature
import sys

LAYOUT='ee8b8a69e561627264c3752a95e56b695e84041cd4cdb2d9f82503a698d361d9'
J='cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'

def need(ok):
    if not ok:
        raise ValueError('HOLD T1 linkage')

def bind241(layout,root,main,paper,same,parent,tables,gain):
    # The authenticated parent supplies original raw TSV bytes, never PC paths.
    need(sha256(layout).hexdigest()==LAYOUT and root.resolve(strict=True)==root)
    pins={name:h for name,h,_ in (line.split('\t') for line in layout.decode().splitlines())}
    need(len(pins)==76 and sys.version_info>=(3,10))
    # CL1329: the two added files of the executed-window fields, checked on disk before any load.
    for name in ('executed29.py','tables29.py'):
        need(sha256((root/name).read_bytes()).hexdigest()==pins[name])
    for name,mod in ((J+'main_candidate_CL1318.py',main),(J+'paper1309.py',paper),
                     (J+'r9_input.py',main.adapter),(J+'primitives.py',main.adapter.r),
                     ('same_pass.py',same),('tables21.py',tables),('gain20.py',gain),
                     ('bridge/parent19.py',parent),('bridge/site18_pc.py',parent.site18_pc),
                     ('bridge/link18.py',parent.site18_pc.link18)):
        path=root/name
        need(Path(mod.__file__).resolve(strict=True)==path and sha256(path.read_bytes()).hexdigest()==pins[name])
    need(sys.modules['paper1309'] is paper and sys.modules['tables21'] is tables)
    need(sys.modules['gain20'] is gain and tables.g is gain)
    need(tuple(k for k,_ in paper.COLUMNS)==same.COLS)
    link=parent.site18_pc.link18
    need((link.MERGED,link.PAPER,link.CALL)==
         (pins[J+'main_candidate_CL1318.py'],pins[J+'paper1309.py'],pins['same_pass.py']))
    used=False
    def consume(reg,source,receiver,reading,observed,offers,leg_fds,cfg,runtime,out,recipient):
        nonlocal used
        need(not used)
        used=True
        need(cfg['scope']==runtime.scope==reading['scope']=='T1' and cfg['model']=='DenseTNT')
        need(source['reader_scope']==receiver['reader_scope']=='T1')
        pin=main.identity(cfg)
        need(pin==reading['configuration']==receiver['configuration']==source['configuration'])
        need(cfg['code']==main.code() and not out.exists())
        # Six arguments including the supplemental same-pass table, no invocation here.
        signature(recipient).bind('T1',pin,'DenseTNT',(),(),{})
        # Original link18.read owns private_pair and verification within the parent.
        return parent.consume241('T1',reg,source,receiver,reading,observed,offers,leg_fds,
                                 cfg,runtime,main,paper,same,out,recipient)
    return consume
