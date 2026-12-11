"""CL568 F3 fixed expectations, saved before the only local execution."""
from pathlib import Path
import hashlib,json,sys
from p14_retry import run_retry,save
C=Path(__file__).resolve().parent;R=C/'records'/'retry_tests';R.mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=[Path(__file__),C/'p14_retry.py',C/'cl568_retry_mock.py']
before={str(p):sha(p) for p in files};save(R/'before.json',before)
expected=dict(success_codes=[255,255,0],success_attempts=3,waits=[60,60],failure_codes=[1],failure_attempts=1,failure_waits=[])
save(R/'expected.json',expected);waits=[];failure_waits=[];observed={}
try:
    out=run_retry([sys.executable,'-B',str(C/'cl568_retry_mock.py'),str(R/'success_counter'),'255,255,0'],'success',R,60,10,waits.append)
    codes=[json.loads(p.read_bytes())['rc'] for p in sorted(R.glob('success_attempt_*.after.json'))]
    assert codes==expected['success_codes'] and waits==expected['waits']
    assert 'attempt=3 rc=0' in out
    for i in range(1,4):
        assert 'attempt=%d'%i in (R/('success_attempt_%02d.stdout.txt'%i)).read_text()
        assert 'attempt=%d'%i in (R/('success_attempt_%02d.stderr.txt'%i)).read_text()
    stopped=False
    try:run_retry([sys.executable,'-B',str(C/'cl568_retry_mock.py'),str(R/'failure_counter'),'1'],'failure',R,60,10,failure_waits.append)
    except RuntimeError as exc:stopped=True;observed['failure_error']=str(exc)
    failcodes=[json.loads(p.read_bytes())['rc'] for p in sorted(R.glob('failure_attempt_*.after.json'))]
    assert stopped and failcodes==expected['failure_codes'] and failure_waits==[]
    observed.update(success_codes=codes,success_attempts=len(codes),waits=waits,failure_codes=failcodes,failure_attempts=len(failcodes),failure_waits=failure_waits)
    save(R/'RESULT.json',dict(passed=True,expected=expected,observed=observed,wait_clock='injected recorder; production interval unchanged'))
    print(json.dumps(dict(expected=expected,observed=observed)),flush=True)
finally:
    after={str(p):sha(p) for p in files};save(R/'after.json',dict(scripts=after,unchanged=after==before));assert after==before
