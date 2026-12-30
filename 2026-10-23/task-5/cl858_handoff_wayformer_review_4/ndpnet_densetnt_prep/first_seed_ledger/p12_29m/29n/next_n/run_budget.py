"""Static planning envelope. Never self-admit. Existing operator owns the actual reservation."""
import sys
from hashlib import sha256
from pathlib import Path
D=Path(__file__).resolve().parent
if sha256((D/'demand.py').read_bytes()).hexdigest()!='36ba268e2640ee0b9441e2674dd864c0489c0e3ce14852a6abc0ae03b036d421':
    raise ValueError('source')
sys.path.insert(0,str(D))
import demand
if Path(demand.__file__).resolve()!=D/'demand.py':raise ValueError('module')
GiB=1<<30
def components():
    # One-stream allowance incl. its window chunks, plus all three manifest byte lengths.
    # Not a statement that a complete stream is loaded.
    terms=demand.estimate(source_buffers=demand.WIRE//3+demand.MANIFEST,
        base_and_decoded=2*GiB,python_per_action=256,per_kept=65536,
        fit_and_draw_extra=4*GiB,process_overhead=2*GiB,margin=2*GiB)
    slack=32*GiB-sum(terms.values())
    if slack<0:raise ValueError('over')
    terms['rss_margin']+=slack
    return terms
def request(joint,tasks,scratch,inodes):
    return demand.demand(joint,components(),86400,tasks,scratch,inodes)
def candidates(joint,sample,env,group,now_ns):
    # Group includes this owner once and any concurrent new cell; old growth belongs in env.
    v,=[d for d in group if d.cell=='NDPNet']
    if v!=request(joint,v.tasks,v.scratch,v.inodes):raise ValueError('budget')
    return demand.assess(joint,sample,env,group,now_ns)
