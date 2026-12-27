"""PC-only. Connect the pinned team #3 synthetic staging harness to the private day sink.
No operational reader. Use the PC22 synthetic predictions and generated coordinates.
"""
import hashlib, sys, json, math
from pathlib import Path
D=Path(__file__).resolve().parent
U=D.parents[5]/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc'
def sha(b):
    return hashlib.sha256(b).hexdigest()
for name,h in [('synthetic_pc','da73c48b2ff4bfc70f716b960e627136ec367c9c4fe66f86f90d7bca7c69757d'),
               ('pairs241','573e56dccec937ae0e1d9477383739f45d454650b132c04940e0ea6a57da6c57'),
               ('own_final','a6c7e78dbca0deb6e196ec4c9c063a926887f4c8ad0c410934a0b8d0a6b2ac4c')]:
    if sha((U/(name+'.py')).read_bytes())!=h:
        raise RuntimeError('team #3 fixture pin')
sys.path.insert(0,str(U))
import synthetic_pc as x
import numpy as np
sinkmod=x.load('wfday.inpass',D.parent/'r2/inpass.py','86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106')
import speed
sys.modules['wfday'].inpass=sinkmod
fps=x.load('wfday.fullpass',D/'fullpass.py','35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b')
base=speed.complete
vel=[]
def tapped(meta,values,h):
    b=base(meta,values,h)
    vel.append(b.speed)
    return b
speed.complete=tapped
packages,commitment={},{}
def write(binding,pair,package):
    pin=x.write(binding,pair,package)
    packages[pair[0]]=package
    return pin
def commit(binding,pins,blob,pin):
    group=x.commit(binding,pins,blob,pin)
    commitment.update(blob=blob,pin=pin,group=group)
    return group
locked=x.own.lock(x.metadata,x.ls,(x.load_window(x.H/'cache',r) for r in x.cache['windows']),x.models,x.C,x.fv)
store=x.Pairs(x.metadata,x.ls,x.ctx.permit['output_binding'],locked,x.own.DELTA_WF,x.adapter,write,commit)
def open_mock(token,binding):
    x.need(token==x.token and binding==store.binding,'staging binding')
    return store
reply=x.app.application(x.ctx,dict(project=x.p),x.NS(verified_first_success=x.mock_archive,open_private_staging=open_mock),x.token)
x.need(store.closed and reply['grant']==x.token and len(packages)==3,'no prelabel closure')
blob,pin=commitment['blob'],commitment['pin']
