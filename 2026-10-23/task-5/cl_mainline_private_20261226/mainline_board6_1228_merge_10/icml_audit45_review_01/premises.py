from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
p=Path(__file__).resolve().parent
root=p.parents[2]
sources=[["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],["cl_mainline_novelty_deep_20261223\\out\\REPORT_NOVELTY_DEEP_20261223.md","8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0"],["cl_mainline_novelty_gate_record_20261223\\GATE_NOVELTY_SUPP01_20261224.md","7ea142caaed81d66771a566cc5a6e146045142042504c2f8f0bb8a6bb16dfb7e"],["cl_mainline_novelty_deep_20261223\\out2\\REPORT_NOVELTY_DEEP_SUPP01_20261223.md","f9ac23918d17384c8970e1518095f51d26d8b0fd09c25d57337958943d01ad46"],["novelty_crossref_20261226\\INDEX_CROSSREF_20261226.md",""],["cl_mainline_novelty_gate_record_20261223\\OWN_LOOKUPS_SUPP01_20261224.md","92ad068c6de22a5ee7b8fcb45d331a9b194180c114c3ef15bbb6a4d25cf346b9"],["cl989_keyan3_dispatch_womd_open_readings\\exec\\PROJECTION_SIGN_FIELDS_20261211.json","487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481"],["cl486_projection_sign_v0_4\\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md","3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"]]
def check(name,obs,want):
    print(name,'observed',obs,'expected',want)
    if obs!=want:raise ValueError(name)
def sha(f):return sha256(f.read_bytes()).hexdigest()
f=root/sources[0][0]
rc=f.with_name('CLAIMS_'+f.stem+'.txt').read_text('utf-8-sig').splitlines()
check("source receipt",rc[-1],"RESULT: PASS")
check("receipt hash",rc[1].split()[-1],sources[0][1])
for i,(k,h) in enumerate(sources):
    if h:check('C%02d '%(i+1)+k,sha(root/k),h)
    else:print('additional source',i+1,k,sha(root/k))
print("No new outcome data. Two constructed equal-probability worlds, action menu {0,3}, no observed state, one frame.")
def avg(z):return sum(z,Q(0))/len(z)
def s(x):return int(x>0)-int(x<0)
for i,(u,want) in enumerate([((1,4),(3,3,Q(3,2),1)),((-1,1),(Q(3,2),0,0,0))],1):
    a=[0,3]
    m=[[abs(x)-abs(x-d) for d in a] for x in u]
    proj=[[s(x)*d for d in a] for x in u]
    def bounds(g):return (avg(list(map(max,g))),max(map(avg,zip(*g))))
    check("world %d projection hindsight, projection decision, ADE hindsight, ADE decision"%i,(*bounds(proj),*bounds(m)),want)
    print('world actions and finite gains',u,m)
print('K is the x axis, L is mean length, one frame, same d_K(v) for all four cases. Errors below are exact, Euclidean lengths of integer Pythagorean triples.')
from math import isqrt
def norm(x,y):
    n=x*x+y*y
    m=isqrt(n)
    if m*m!=n:raise ValueError('non-exact triangle')
    return m
for v,u,want in [((0,3),(0,4),(3,3,3)),((0,3),(0,1),(-1,3,3)),((0,3),(0,-4),(-3,-3,3)),((4,3),(0,3),(-1,3,3))]:
    cert=s(u[1])
    achieved=abs(u[1])-norm(u[0]-v[0],u[1]-v[1])
    check('u=%s v=%s: R, aim, distance'%(u,v),(achieved,v[1]*cert,abs(v[1])),want)
print('All checks are transcription or hand examples. No simulation, fitting or sampling from observed outcomes.')
print('RESULT: PASS')
