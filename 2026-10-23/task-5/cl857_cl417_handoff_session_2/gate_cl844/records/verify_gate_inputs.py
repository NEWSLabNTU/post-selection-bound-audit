"""Verify bound review inputs and reproduce jackknife from released aggregates only."""
from pathlib import Path
import hashlib, re, csv, math, statistics, json
ROOT=Path(r'D:\Codex\2026-10-23\task-5')
REVIEW=ROOT/'cl844_cl417_design_amendment_01/codex/CODE_REVIEW_CL844_CODEX.md'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def check(label, got, expected):
    print(f'{label}: observed={got} expected={expected}')
    if got != expected: raise AssertionError(label)
check('review sha',sha(REVIEW),'365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5')
receipt=REVIEW.with_name('CLAIMS_CODE_REVIEW_CL844_CODEX_2.txt').read_text(encoding='utf-8')
check('receipt final',receipt.splitlines()[-1],'RESULT: PASS')
check('receipt digest present',sha(REVIEW) in receipt,True)
n=0
for line in REVIEW.read_text(encoding='utf-8').splitlines():
    if re.match(r'^C\d+ \| sha \| ',line):
        key,_,path,expected=line.split(' | ')
        check(key+' '+path,sha(ROOT/path.removeprefix('T5\\')),expected)
        n+=1
check('bound sha claims',n,35)
p=ROOT/'cl826_cl417_pc_train_scoring/run_02/CL826_OMIT_ONE_POINTS.csv'
check('omit input sha',sha(p),'8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23')
rows=list(csv.DictReader(p.open(encoding='utf-8')))
v=[r for r in rows if r['metric']=='J' and r['omit_kind']=='vehicle']
print('vehicle rows',json.dumps(v,ensure_ascii=False))
vals=[float(r['e_mm']) for r in v]
check('n vehicles',len(vals),7)
jack=math.sqrt((len(vals)-1)/len(vals)*sum((x-statistics.mean(vals))**2 for x in vals))
old=ROOT/'cl844_cl417_design_amendment_01/codex/records/verification.txt'
stored=float(re.search(r'vehicle jackknife SE=([0-9.]+)',old.read_text(encoding='utf-8')).group(1))
check('jackknife nine decimals',f'{jack:.9f}',f'{stored:.9f}')
check('jackknife three decimals',f'{jack:.3f}','2.091')
print(f'JACKKNIFE full_precision={jack!r} mm; historical printed={stored!r} mm; exact equality to decimal 2.091 is not asserted')
print('RESULT: PASS')
