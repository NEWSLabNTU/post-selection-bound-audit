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
pair(*["cl_supp04_paired_futures_20261229\\next_n\\step_p\\HANDOFF_SKEW_29P.md","1ac06b33e60caa6924a665c96e3a5924c06528bee03ba213f6e13ed506c1a2b8"],*["cl_supp04_paired_futures_20261229\\next_n\\step_p\\CLAIMS_HANDOFF_SKEW_29P.txt","e545a819ff87ace5a50a67c58bc90b582b26166f4bfea96a6cdba551419642de"])
items={"16":["cl_supp04_paired_futures_20261229\\fixtures.py","67f831191d5a04c4b8f47fd7d41eb616fab10cdafbfcb4e63760beaf8ac8b53e"],"17":["cl_supp04_paired_futures_20261229\\paired_b3.py","da01e83ee6ec089343ef617c8a6c91de05d62dd49d8f25f29c176d9a60cb708c"],"21":["cl_supp04_paired_futures_20261229\\base.py","c9f7af7aad8e3eed421cd7161712e1ac8a922a3c71917ad1314c18cf2816f6fa"],"28":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\skew_selection.py","57efc59e984e506af411b642e2fc5678a2c6b57ed9994044fc18e2168d41809f"],"35":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\skew.txt","a39d4f381162e23ffcbec5de44c219c604f589ed53a207a724e9cc12f07a152e"],"37":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261006.npz","b2029eae1d64b227f22aaba687c7da5db0d3a549931ea0bd88dbb5d66f8fcbf6"],"38":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261007.npz","47667af32b1093bb878aa3396759193260021d3ffa30c55422e0050aac015e46"],"39":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\seed_20261008.npz","2d7ee5ef23ddfd0ae2d918d3549768247165b8a4c31ddc59e77ea9f1598b8543"],"40":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\paired.npz","05c83c97fde54102104dd381b26e9f579331fade9f8c1d00d370657098582baa"],"41":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\coverage_p.py","47ad74f786f3befb68da3a6a71468a63ff9a78cbbaa523ef8e7422f35ffc1b48"],"42":["cl_supp04_paired_futures_20261229\\next_n\\step_p\\records\\coverage.txt","3fed68ed1e8885314bdb22757118171c5f73dbd9d690a78780d87c281609c828"]}
for i,(f,h) in items.items():test("synthetic_29P "+i,sha(f),h)
