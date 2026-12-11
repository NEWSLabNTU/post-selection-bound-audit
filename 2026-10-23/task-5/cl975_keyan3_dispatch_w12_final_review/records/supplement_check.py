from pathlib import Path
import hashlib
import sys
root = Path(__file__).resolve().parents[2]
review = Path(__file__).resolve().parents[1]
supp = root / 'cl980_keyan3_supp01_cl975_r1_report'
report = root / 'cl965_heldout7b_apply_entry/exec/REPORT_CL965.md'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def lines(path):
    return path.read_text(encoding="utf-8-sig").splitlines()
def require(actual, expected):
    print("expected", expected, "observed", actual, flush=True)
    if actual != expected:
        sys.exit(1)
if sys.argv[1] == 'check':
    doc = supp / 'SUPPLEMENT_01_CL975_R1_REPORT.md'
    require(digest(doc), '969cf1cc2406aed0b4d43873ca2274784ad9ea1b117ea81719111697e16bca7c')
    receipt = lines(supp / 'CLAIMS_SUPPLEMENT_01_CL975_R1_REPORT.txt')
    require(receipt[-1], 'RESULT: PASS')
    require(any('after fill: '+digest(doc) in line or 'draft sha256: '+digest(doc) in line for line in receipt), True)
    for line in lines(doc):
        if ' | sha | T5' in line:
            claim, _, path, expected = line.split(' | ')
            print(claim,path)
            require(digest(root / path[3:]), expected)
        if ' | line | T5' in line:
            claim, _, path, number, clause = line.split(' | ')
            observed = lines(root / path[3:])[int(number)-1]
            print(claim,observed)
            require(clause.split('"')[1] in observed,True)
else:
    for n, line in enumerate(lines(report), 1): print(f'{n}: {line}')
