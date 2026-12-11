"""Freeze (step 0.7): every code file and the analysis test output, before any forward."""
import sys,json
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mf_common import ROOT,FROZEN_FILES,sha,utc,check,write
check(not (ROOT/'FREEZE.json').exists(),'FREEZE.json exists')
check('ALL TESTS PASSED' in (ROOT/'tests/test_output.txt').read_text(encoding='utf-8'),'analysis tests not passed')
for m in ('SF','WF'): check(json.loads((ROOT/f'precheck/precheck_{m}.json').read_text())['passed'],'precheck '+m)
check(not any((ROOT/d).exists() and any((ROOT/d).iterdir()) for d in ('verify','formal')),'forwards before freeze')
write('FREEZE.json',dict(utc=utc(),files={p:sha(ROOT/p) for p in FROZEN_FILES},note='Any change after this point is a deviation: stop and wait for user approval.'))
print('FROZEN',len(FROZEN_FILES),flush=True)
