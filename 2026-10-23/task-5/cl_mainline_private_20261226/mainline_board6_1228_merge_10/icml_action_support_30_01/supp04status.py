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

pair("cl_mainline_coord_resume_20261226\\takeover\\SIGNED_AND_DISPATCH_SUPP04_29J.md","c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29P.md","2f80a38422f9d26d1a178d98ea15f43bbde6118138d0c431b4af82ea960c3bd7","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29P.txt")
pair("cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29P_UPDATE01_r2.md","fd933e56262181d580b11877db205a98f654a90283cd88c92d2f2d7a55f433ca","cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29P_UPDATE01_r2.txt")