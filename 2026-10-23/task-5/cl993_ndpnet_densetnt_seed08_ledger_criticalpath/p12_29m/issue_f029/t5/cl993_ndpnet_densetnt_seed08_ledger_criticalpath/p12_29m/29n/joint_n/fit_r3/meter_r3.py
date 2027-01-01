"""DenseTNT B, P12. Called by authenticated original-site custody only.
No executable main, no free entry-point argument, no credential, no data locator in env.
"""
from pathlib import Path
from hashlib import sha256
import sys
import json
import os
import time

D=Path(__file__).resolve().parent
J=D.parent
T=D.parents[4]
NAME='DenseTNT'
BASIS='2f059778f4adfac7f60b98a0e580722928aa9e7945602646209ad7bba339fb3b'
LOCAL={
 "budget_joint.py": "8f956f8eec71606a522d99afdb155448769e950652e8c09c33c2961f730d1248",
 "project_joint.py": "bb293903c82d15f6dad3187bd5ccea24b36cc7e28c388a5b3a0a69f5c96d655a",
 "read_joint.py": "1e2d1a301d6c0c9ee6691f02d4710e2fc3f211a07a56a9ea6110dbcdbaf8241e"
}

def need(value,why):
    if not value:
        raise ValueError(why)

def verify(p,h):
    need(p.resolve()==p and p.is_file(),'origin')
    data=p.read_bytes()
    need(sha256(data).hexdigest()==h,'software')
    return data

def engine():
    refs=json.loads(verify(D/'basis.json',BASIS))
    for role in ('link','fit','supervisor','measure','meter','fields','job','consumer','reader','primitive','r9','anchor'):
        rel,h=refs[role]
        verify(T/rel,h)
    for k,v in LOCAL.items():
        verify(J/k,v)
    program=T/refs['link'][0]
    sys.path.insert(0,str(program.parent))
    import link_n
    need(Path(link_n.__file__).resolve()==program and link_n.ROOT==T,'executor')
    return link_n

def load_worker(link):
    # Only in the worker, never after the parent has loaded the other model's R9.
    refs=json.loads(verify(D/'basis.json',BASIS))
    software=dict(refs[k] for k in ('reader','consumer','job'))
    ctx=link.load(NAME,software=software)
    sys.path[:0]=[str(J),str(J.parent),str(Path(link.__file__).parent/'r3')]
    import read_joint as reader
    import fit_n_r3 as fit
    import numpy.ma
    import numpy.random
    for m,path in [(reader,J/'read_joint.py'),(reader.core,J/'project_joint.py'),
                   (reader.budget_joint,J/'budget_joint.py'),(reader.a,J.parent/'anchor_n.py'),
                   (fit,Path(link.__file__).parent/'r3'/'fit_n_r3.py')]:
        need(Path(m.__file__).resolve()==path,'module')
    need(ctx.name==NAME and ctx.reader is reader.core.m and
         ctx.reader.world.link is ctx.job.link and
         ctx.reader.r9 is not ctx.job.f.ndp.r9 and ctx.reader.r9.r is not ctx.job.f.ndp.r,
         'module-isolation')
    need('fit_n_final' not in sys.modules and fit.teacher.__module__=='fit_n_r3'
         and fit.orig.Grid.grid_thresholds.__globals__['math'] is fit.math,'r3')
    need(ctx.teacher is fit.teacher and ctx.Engine31H2 is ctx.job.measured_next.Engine31H2,
         'common-31f')
    return ctx,reader,fit.teacher
