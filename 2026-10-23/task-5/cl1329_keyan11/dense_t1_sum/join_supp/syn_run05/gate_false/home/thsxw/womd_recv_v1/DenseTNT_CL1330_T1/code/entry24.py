"""Dormant T1 binding. Original operator authenticates this file, layout, code
and fresh T1 authority before loading. No CLI, source, grant or journal here.
Use an isolated T1 process, root and nested cl1257_main on the approved path.
LAYOUT is a cross-site inventory, not a request to stage all files on 118.
"""
from pathlib import Path
from hashlib import sha256
from inspect import signature
import sys

LAYOUT='ea4f5f1e14291dccf41b8d206fd934777de1f31942ae75ffcda9f7577747db1d'
J='cl436_womd_reader_implementation/k31_cl1027/cl1257_main/'

def need(ok):
    if not ok:
        raise ValueError('HOLD T1 linkage')

def bind241(layout,root,main,paper,same,parent,tables,gain):
    # The authenticated parent supplies original raw TSV bytes, never PC paths.
    need(sha256(layout).hexdigest()==LAYOUT and root.resolve(strict=True)==root)
    pins={name:h for name,h,_ in (line.split('\t') for line in layout.decode().splitlines())}
    need(len(pins)==90 and sys.version_info>=(3,10))
    for name,h in pins.items():
        path=root/name
        need(path.resolve(strict=True)==path and sha256(path.read_bytes()).hexdigest()==h)
    for name,mod in ((J+'main_candidate_CL1318.py',main),(J+'paper1309.py',paper),
                     (J+'r9_input.py',main.adapter),(J+'primitives.py',main.adapter.r),
                     ('same_pass.py',same),('tables21.py',tables),('gain20.py',gain),
                     ('bridge/parent19.py',parent),('bridge/site18_pc.py',parent.site18_pc),
                     ('bridge/link18.py',parent.site18_pc.link18)):
        path=root/name
        need(Path(mod.__file__).resolve(strict=True)==path and sha256(path.read_bytes()).hexdigest()==pins[name])
    # Refuse a bare import resolved to an E9-only or cached foreign core.
    need(sys.flags.isolated and sys.flags.dont_write_bytecode)
    reader=main.r
    core=reader.cl298_core
    need(sys.modules.get('reader_r2') is reader and sys.modules.get('cl298_core') is core)
    for rel,mod in (('cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/reader_r2.py',reader),
                    ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298/cl298_core.py',core)):
        file=root/rel
        need(Path(mod.__file__).resolve(strict=True)==file and sha256(file.read_bytes()).hexdigest()==pins[rel])
    need(core.RSS_LIMIT_GB==32.0 and core.score_ext.__globals__ is vars(core))
    need(reader.fit.__globals__.get('cl298_core') is core)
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
