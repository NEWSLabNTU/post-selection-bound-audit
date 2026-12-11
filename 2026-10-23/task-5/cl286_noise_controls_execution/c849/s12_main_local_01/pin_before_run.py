from pathlib import Path
import hashlib,json,difflib
R=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=['f4_main_auth.py','f4_main_driver.py','closeout_logic.py','sitecustomize.py','p14_common.py','build_fixture.py','preflight_r2.py','PLAN_r2.md','CODE_REVIEW_S12.md','CODE_REVIEW_COVERAGE.json']
for n in files:
    p=R/n
    if p.suffix=='.py':compile(p.read_bytes(),str(p),'exec')
review=json.loads((R/'CODE_REVIEW_COVERAGE.json').read_bytes())
for name,row in review['sources'].items():
    assert sha(Path(row['path']))==row['sha256'],name
pf=json.loads((R/'records/PREFLIGHT_r2.json').read_bytes())
assert pf['passed'] and pf['completed'] and pf['first_error'] is None
out={n:sha(R/n) for n in files}
(R/'diffs').mkdir()
for n in ['f4_main_auth.py','f4_main_driver.py','p14_common.py','sitecustomize.py','build_fixture.py']:
    for label,old in [('s11',R.parent/'s11_main_local_01'/n),('s7',R.parent/'s7_f4_01/payload'/n)]:
        if old.is_file():
            diff=''.join(difflib.unified_diff(old.read_text(encoding='utf8').splitlines(True),(R/n).read_text(encoding='utf8').splitlines(True),fromfile=str(old),tofile=str(R/n)))
            (R/'diffs'/(label+'_'+n+'.diff')).write_text(diff,encoding='utf8')
for old,new in [('preflight.py','preflight_r2.py'),('PLAN.md','PLAN_r2.md')]:
    (R/'diffs'/(old+'.diff')).write_text(''.join(difflib.unified_diff((R/old).read_text(encoding='utf8').splitlines(True),(R/new).read_text(encoding='utf8').splitlines(True),fromfile=old,tofile=new)),encoding='utf8')
with (R/'records/PRE_RUN_PINS.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps(dict(pins=out,preflight_checks=len(pf['checks']),preflight_all_match=all(x['match'] for x in pf['checks'])),indent=2))
