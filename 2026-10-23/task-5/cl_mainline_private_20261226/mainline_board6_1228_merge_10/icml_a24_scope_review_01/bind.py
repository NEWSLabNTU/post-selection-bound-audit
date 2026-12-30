import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
def pair(doc,expect=None,rec=None,pin=None):
    f=Path(doc)
    r=Path(rec) if rec else f.with_name('CLAIMS_'+f.stem+'.txt')
    test(str(r)+' exists',r.is_file(),True)
    if pin: test('receipt',sha(r),pin)
    lines=r.read_text('utf-8-sig').strip().splitlines()
    test('receipt last line',lines[-1],'RESULT: PASS')
    h=next(l.split(': ')[-1] for l in lines if l.startswith('draft sha256 after fill:'))
    if expect: test('pinned receipt binding',h,expect)
    test(str(f),sha(f),h)
docs=["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_A24_29M.md","cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_AB_AUX_29M_r3.md","cl_mainline_coord_resume_20261226\\takeover\\AUX_REAL_PORTS_29Q5.md","cl_mainline_coord_resume_20261226\\takeover\\AUX_NEXT_29Q7.md","cl_mainline_coord_resume_20261226\\takeover\\AUX_PRODUCE_30G.md","cl_mainline_coord_resume_20261226\\takeover\\AUX_LOCAL_GAPS_29P.md"]
for i,doc in enumerate(docs):
    pair(doc,'2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27' if i==0 else None)
