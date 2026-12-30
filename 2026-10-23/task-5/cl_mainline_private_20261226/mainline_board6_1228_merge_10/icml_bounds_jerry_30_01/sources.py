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
a={"k4":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_K407_118_20261228_r2.md","0321b1d54e555a3010fc4a1f985521f428089cc4bccea629b8ee0d0a16d5d3fb"],"decision":["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1","cl_mainline_mtr_nuplan_heldout_20261225\\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt"],"walk":["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md","7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4"],"dev":["cl259_direction_prior_selection_controls\\REPORT_CL259.md","0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37"]}
for n in ('k4','decision','walk'):pair(*a[n])
p,h=a['dev']
line=next(x for x in Path(p).with_name('SHA256SUMS_CL259.txt').read_text('utf-8-sig').splitlines() if x.endswith('REPORT_CL259.md'))
test('CL259 listed report',line.split()[0],h)
test('CL259 report',sha(p),h)
