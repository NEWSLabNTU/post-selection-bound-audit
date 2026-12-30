"""Independent 29O controller-side projection for the unchanged DenseTNT checks.
All arguments are supplied. Nothing sampled here. Keep the ledger entries and
the two current-space comparisons separate. No grant, retry, or allocation.
"""
from pathlib import Path
from hashlib import sha256
import sys
P=Path(__file__).resolve().parent.parent/'ready2'
def need(x,k):
    if not x:raise ValueError(k)
def pin(name,h):
    p=P/name
    need(p.resolve()==p and sha256(p.read_bytes()).hexdigest()==h,'software')
pin('startup_room.py','9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae')
pin('dense_ready.py','cba350aa2065ecce7f98959060cc5327ba404f2df44df843cd33a0123142df61')
sys.path.insert(0,str(P))
import startup_room as sr, dense_ready as dt
need(Path(sr.__file__)==P/'startup_room.py' and Path(dt.__file__)==P/'dense_ready.py','origin')

def compare(*,frsize,extra_bytes,extra_nodes,ceiling_bytes,ceiling_nodes,
            resources,control_bytes):
    """In-lock. Use actual charge granularity or an established conservative
    upper unit. The extra amounts must already include any additional costs.
    No implicit unlimited quota, free-space assumption or issue authority.
    """
    for v in (frsize,ceiling_bytes,ceiling_nodes):
        need(type(v) is int and v>0,'input')
    extra=dict(frsize=frsize,other_bytes=extra_bytes,other_inodes=extra_nodes)
    offered=dt.increment(**extra)
    fit=sr.headroom(**extra,resources=resources,control_bytes=control_bytes)
    reserved=(resources['scratch'],resources['inodes'])
    cost=(offered['scratch'],offered['inodes'])
    loss=(ceiling_bytes-reserved[0],ceiling_nodes-reserved[1])
    net=(reserved[0]-cost[0],reserved[1]-cost[1])
    return dict(cost=cost,reserved=reserved,remaining=loss,covered=net,
                margins=fit,fit=sr.enough(fit) and min(loss+net)>=0)

def check_and_render(*,ceiling_bytes,ceiling_nodes,**inputs):
    """Hand-off to the original in-memory renderer, still no write or issue."""
    q=compare(frsize=inputs['frsize'],extra_bytes=inputs['other_bytes'],
       extra_nodes=inputs['other_inodes'],ceiling_bytes=ceiling_bytes,
       ceiling_nodes=ceiling_nodes,resources=inputs['echo']['resources'],
       control_bytes=len(inputs['approved']))
    need(q['fit'],'disk-review')
    return dt.render_for_holder(**inputs)
