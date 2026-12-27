"""Build the local review set from pinned source text. No execution of a candidate."""
import ast,hashlib,difflib
from pathlib import Path
d=Path(__file__).resolve().parent
x=d.parent/'cl1311_mtr139_r2'
a=d.parent/'cl1314_mt'/'acceptance.py'
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes()
    if sha(b)!=h:raise ValueError('source')
    return b.decode('utf8')
def part(n):return (d/n).read_text(encoding='utf8')
def put(n,s):
    b=s.encode('utf8')
    if n.endswith('.py'):ast.parse(b)
    with (d/n).open('xb') as f:f.write(b)
    print(n,sha(b))
def diff(a,b,old,new):
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),old,new))
origin=pin(a,'391d993b97983f73c70519b60539e7ba70af89a13af832f7b7ebc94831df5563')
old=pin(x/'collect.py','9ed7e52ce4b2120505617156481933d0dc01bd54ddb90d4e8f52e01413a8c0ce')
r=pin(x/'reconcile.py','fb0f90c3edb74d59e8bc5d5ec324346d4dcc4d4dd093b8b3cd6700f28508aeb1')
core=origin[origin.index('import hashlib'):origin.index('def cover(')]
# Replace text-output comparisons with direct checks of the original bytes.
cl=origin[origin.index('    z=json.loads(closed)'):origin.index('def review139(')]
cl='\n'.join(t for t in cl.splitlines() if not t.strip().startswith('exact('))+'\n'
cl="""def bound_closure(seed,release,closed):
    need(seed=='07')
    rel=json.loads(release)
    need(rel['run']==RUN and rel['chain']==CHAIN and rel['package']==PACKAGE)
"""+cl
body=part('terminal_body.py.in')
shared=core+part('summary_checks.py.in')+'\n'
terminal=shared+cl+body
put('terminal07.py',terminal)
constants=body[body.index("SEED="):body.index("HOME=")]
gate=shared+constants+'TERMINAL_SHA='+repr(sha(terminal.encode()))+'\n'+part('gate_body.py.in')
put('gate_pc.py',gate)
# Prospective only. Feed original raw bytes directly inside reconcile, not after close.
cover=origin[origin.index('def cover('):origin.index('def review06(')]
loop=origin[origin.index('        need(i<W'):origin.index('    need(h.hexdigest()==evidence')]
stream=core+cover+"""class OrderedReview:
    def __init__(self):
        self.rows=[]
        self.windows=set()
        self.masks=Counter()
        self.h=hashlib.sha256()
    def push(self,raw):
        rows,windows,masks=self.rows,self.windows,self.masks
        i=len(rows)
        self.h.update(hashlib.sha256(raw).digest())
        d=json.loads(raw)
"""+loop+"""    def finish(self,evidence):
        need(self.h.hexdigest()==evidence['ordered_window_hashes'])
        need(sum(self.masks.values())==evidence['union'])
        cover(self.rows,evidence['summary'])
        return [self.masks[i] for i in range(1,8)]
"""
put('ordered_review.py',stream)
candidate=r.replace('def reconcile(root):','''from ordered_review import OrderedReview

def reconcile(root,*,project=False):
    review=OrderedReview() if project else None''').replace('        h.update(','''        if review is not None:review.push(raw)
        h.update(''').replace('    return dict(union=', '    evidence=dict(union=')
candidate+="""
    if review is not None:evidence['masks_1_to_7']=review.finish(evidence)
    return evidence
"""
put('reconcile_candidate.py',candidate)
control=pin(x/'control.py','756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390')
proposal=control.replace('    diagnostics=reconcile(root)','    diagnostics=reconcile(root,project=True)')
if proposal==control:raise ValueError('integration')
put('terminal.diff',diff(old,terminal,'original/collect.py','terminal07.py'))
put('stream.diff',diff(origin,stream,'original/acceptance.py','ordered_review.py')+
    diff(r,candidate,'original/reconcile.py','prospective/reconcile.py')+
    diff(control,proposal,'original/control.py','prospective/control.py'))
members=['assemble.py','terminal_body.py.in','gate_body.py.in','summary_checks.py.in','terminal07.py',
         'gate_pc.py','terminal.diff','ordered_review.py','reconcile_candidate.py','stream.diff']
put('REVIEW.tsv',''.join(sha((d/n).read_bytes())+'\t'+n+'\n' for n in members))
