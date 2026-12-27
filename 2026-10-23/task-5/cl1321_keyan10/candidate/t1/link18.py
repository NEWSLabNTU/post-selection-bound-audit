"""Local candidate for the original CL1315 bridge package. No release or data rights.
Never route a C message through the ordinary B3 channel or archive.
"""
import io
import sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from . import downstream as d
from .transfer import B1,B2,SEEDS,need,sha
from .reader import ident

MERGED='bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893'
PAPER='b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2'
CALL='1199a72318da33c320eed41b9e497df0d5d7f3b73b6fd6bdfbbb49b0135b6de6'

def private_pair(reg,source,receiver,reading):
    # Validate these paired grants before activating either endpoint.
    need(source['stage']=='B2-private-link' and receiver['stage']=='table-consumer')
    need(source['host']=='118' and receiver['host']=='241')
    need(reading['scope'] in ('E9','T1') and ident(receiver)==reading['table_plan'])
    need(reading['configuration']==receiver['configuration'])
    need(reading['scope']==receiver['reader_scope'])
    for key in ('configuration','reader_scope','refs','builds','main_builds','closes',
                'tables','pair','pins','weights','max_table_bytes','seeds'):
        need(receiver[key]==source[key])
    need(receiver['pins']['B1']==B1 and receiver['pins']['B2']==B2)
    need(receiver['builds']==receiver['main_builds'])
    for p in (source,receiver):
        need(p['through_B3'] is False and p['payload_only']=='restricted-calibration')
        need(reg.verify_original_release(ident(p),p['stage'],p['attempt']) is True)
    need(reg.verify_original_release(ident(reading),'reader-input',reading['attempt']) is True)
    for k in ('owner_source_ruling','B5','active_release'):
        key={'owner_source_ruling':'ruling','B5':'B5','active_release':'activation'}[k]
        need(reg.verify_bound_evidence(k,reading[key],reading) is True)

class Provider:
    # One authenticated NPZ buffer from origin.binding. Do not reopen or rewrite.
    def __init__(self,cap):self.cap=cap
    def verified_grant(self,*args):return self.cap.verified_grant(*args)
    def restricted_handoff_once(self,s,w,build,close,table,raw):
        need(sha(raw)==table and len(raw)<=self.cap.p['max_table_bytes'])
        with np.load(io.BytesIO(raw),allow_pickle=False) as z:
            need(sorted(z.files)==['cuts','support','values'])
            cuts,n,v=z['cuts'],z['support'],z['values']
            need(cuts.dtype.str==v.dtype.str=='<f8' and n.dtype.str=='<i8')
            need((cuts.shape,n.shape,v.shape)==((9,),(10,),(10,30,2)))
            need(np.isfinite(cuts).all() and np.isfinite(v).all() and (n>=5).all())
        return self.cap.restricted_handoff_once(s,w,build,close,table,raw)

def provide(reg,source,receiver,reading,observed,private_pipes):
    private_pair(reg,source,receiver,reading)
    cap=d.private_cap(reg,'B2-private-link',source,observed)
    d.check_seed(source['origin'])
    for s in SEEDS:
        with cap.one(s,private_pipes) as pipe:
            need(pipe.receive('table-ready')==cap.header(s))
            cap.claim('private-source-read',s)
            need(d.origin.private_table_envelope(Provider(cap),s) is True)
    return cap.record('private-close',0,dict(plan=cap.pin,seeds=cap.order))

def evidence_only(reg,proposal,decision):
    return d.b5(reg,proposal,decision)  # No source mutation, score, output or reader.

def read(reg,source,receiver,reading,observed,private_pipes,cfg,runtime,main,paper,same,out,recipient):
    need(cfg['scope']=='T1')  # separate T1 deployment only
    private_pair(reg,source,receiver,reading)
    need(cfg['scope']==reading['scope']==runtime.scope and cfg['model']=='DenseTNT')
    need(sys.modules.get('paper1309') is paper and callable(recipient))
    for m,h in ((main,MERGED),(paper,PAPER),(same,CALL)):need(sha(Path(m.__file__).read_bytes())==h)
    pin=main.identity(cfg)
    need(pin==ident(cfg)==reading['configuration'] and not out.exists())
    link=d.ReaderLink(reg,reading,cfg,main.adapter,receiver,observed,private_pipes)
    # Leave release, verification, all seed reservations and original acceptance to main.execute.
    sink=paper.PaperSummary(pin,'DenseTNT')
    wrapped=SimpleNamespace(scope=runtime.scope,dense_binding=link,paper_summary=sink,
        released=runtime.released,verify=runtime.verify,reserve=runtime.reserve,accept=runtime.accept)
    def finish(model,passed,rows):
        need(link.tables==link.used==set(SEEDS) and link.private.order==list(SEEDS))
        need(model=='DenseTNT' and rows is sink.rows and passed==sink.table.passing)
        # No individual data or private vectors to the paper recipient.
        need(cfg['scope']=='T1')
        return recipient(cfg['scope'],pin,model,passed,rows,sink.side21)
    result=same.k31(main,paper,cfg,pin,wrapped,out,finish)
    need(result['model']=='DenseTNT')
    return link.private.record('table-consumption-close',0,dict(plan=link.private.pin,seeds=link.private.order))
