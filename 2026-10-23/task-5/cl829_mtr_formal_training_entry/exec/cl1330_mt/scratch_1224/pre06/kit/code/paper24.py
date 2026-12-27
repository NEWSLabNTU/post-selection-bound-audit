"""Same-table extension. No file or experiment access. Inputs are paper23 rows."""
import csv
from io import StringIO
from math import isfinite,fsum
import paper23 as p

EXTRA=('N6_positive_mm','N6_negative_mm','N6_abs_mm','oracle_positive_mm','oracle_negative_mm')
def extend(rows):
    seen=set()
    output=[]
    for r in rows:
        p.require(len(r)==len(p.HEAD) and r[:2] in p.LINES.values() and tuple(r[:3]) not in seen)
        seen.add(tuple(r[:3]))
        d,i,a,hs,hn,x,y,ci,ca,oracle=r[3:]
        if d is not None:p.close(d,d)
        p.require(d is not None or all(v is None for v in r[4:]))
        # Retain primary in the absence of the four supplemental means.
        if any(v is None for v in (hs,hn,x,y)):
            ext=(None,)*5
        else:
            p.require(min(hs,hn,x,y)>=0 and all(isfinite(v) for v in (hs,hn,x,y)))
            av=hn-hs
            improve=d-av
            for u,v in [(a,av),(i,improve),(ci,x-improve),(ca,y-av),(oracle,d-hn)]:
                if u is not None:p.close(u,v)
            change=x+y
            ext=(change,change-d,2*change-d,x,x-(d-hn))
            p.require(all(v>=-1e-9 for v in ext))
            p.close(ext[0]-ext[1],d)
            p.close(ext[3]-ext[4],d-hn)
        output.append(tuple(r)+ext)
    return tuple(output)

def tabulate(text):
    # Accept the private in-memory TSV from paper_routes23 or paper23.tsv.
    stream=csv.reader(StringIO(text),delimiter='\t')
    p.require(tuple(next(stream))==p.HEAD)
    rows=extend(tuple(r[:3])+tuple(float(x) if x else None for x in r[3:]) for r in stream)
    dst=StringIO()
    w=csv.writer(dst,delimiter='\t',lineterminator='\n')
    w.writerow(p.HEAD+EXTRA)
    w.writerows(rows)
    return dst.getvalue()

def t1(receiver):
    import paper_routes23 as r
    return tabulate(r.t1_table(receiver))
def wf(core,supplement):
    import paper_routes23 as r
    return tabulate(r.wf(core,supplement))
def plan(line,registered,approved):
    import paper_routes23 as r
    return tabulate(r.plan(line,registered,approved))
def mtr_f(points,side):
    import paper_routes23 as r
    return tabulate(r.mtr_f(points,side))
