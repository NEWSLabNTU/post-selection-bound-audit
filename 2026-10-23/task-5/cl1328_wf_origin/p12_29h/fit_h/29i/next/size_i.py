"""Byte models only. No stage attempt and no claim about measured memory."""
import ast, hashlib, struct
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
PINS={
 "15": [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 "16": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "20": [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 "73": [
  "cl1329_keyan11/primary_29a/p12_29h/paired_h.py",
  "27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"
 ]
}
def ck(k,w,g):
    print(k,'expected',w,'observed',g,'MATCH' if g==w else 'HOLD',file=o)
    if g!=w:raise SystemExit(2)
def text(i):
    path,pin=PINS[str(i)]
    b=(T/path).read_bytes()
    ck('source '+str(i),pin,hashlib.sha256(b).hexdigest())
    return b.decode('utf8')
def constant(s,k):
    return ast.literal_eval(next(n.value for n in ast.parse(s).body if isinstance(n,ast.Assign)
                                 and getattr(n.targets[0],'id','')==k))
def run():
    s,t,g,p=map(text,(15,16,20,73))
    a,b,n,d,r,k=constant(s,'COUNTS')
    tags=constant(g,'TAGS')
    seeds=len(tags)
    draws=constant(p,'N')
    ck('roster balance',a-b,n)
    ck('fixed tags in recipe',('06','07','08'),tags)
    ck('outside candidates by 31 slots',31*k,r)
    F,I,H,D8=map(struct.calcsize,('<f','<q','<h','<d'))
    ck('element widths',(4,8,2,8),(F,I,H,D8))
    for m,indices in ((s,[10,68,69,74,79,85,100,104,105,106,107,108,110]),
                      (t,[177,178,179,180,206,207,208,209,210]),
                      (g,[53,54,55,62,64,66,67,69,74,75]),(p,[11,14,15,16,32,86,87,88,89,90])):
        for j in indices:print('definition',j,m.splitlines()[j-1].strip(),file=o)
    rows=n+d+r
    sel=30*2*D8
    total=seeds*rows*(6*60*5*F+6*F+H)
    # Independent split by plane family.
    ck('raw tensor split bytes',total,seeds*(sum(q*6*60*5*F for q in (n,d,r))+rows*6*F+rows*H))
    sizes={'raw_fields_across_three':total,'top_m_three':rows*sel*seeds,
           'native_and_delta_three':(n+r)*sel*seeds,'draw_schedule_one':n*draws*I,
           'one_F0_copy':seeds*n*36*D8}
    for name,q in sizes.items():print(name,'B',q,'GiB',format(q/(1<<30),'.4f'),file=o)
    print('raw fields = uncompressed sums, not disk bytes. Distinct lifetimes. Excludes indexes, objects, '
          'overheads, histories, active blocks, fitted tables, paired solver, outputs and libraries. '
          'No prediction of elapsed time or upper bound on memory.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/space.txt').open('x',encoding='utf8',newline='\n') as o:run()
