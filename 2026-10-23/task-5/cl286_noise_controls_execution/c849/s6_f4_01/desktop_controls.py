"""Pre-send positive/negative guard and exact native controller path checks."""
from pathlib import Path
import hashlib,importlib.util,json,sys
R=Path(__file__).resolve().parent
T5=R.parents[2]
from f4_guard import install
install()
rows=[]
protected=T5/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
try:
    protected.open('rb')
except PermissionError as exc:
    rows.append(dict(property='protected open blocked before filesystem',observed=str(exc),expected='CL849 S6 protected path blocked before open'))
    assert str(exc)=='CL849 S6 protected path blocked before open'
else:raise AssertionError('operational log guard did not block')
raw=(R/'SYNTHETIC_BASELINE.md').read_bytes()
rows.append(dict(property='synthetic baseline readable',observed=len(raw),expected='positive'))
assert len(raw)>0
sources={}
for revision in (11,12):
    src=T5/('cl286_noise_controls_execution/amendment04_revision%d_candidate/amendment04/cl286_controller.py'%revision)
    sys.path.insert(0,str(src.parent))
    spec=importlib.util.spec_from_file_location('s6_controller_%d'%revision,src)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    sources[str(src)]=hashlib.sha256(src.read_bytes()).hexdigest()
    assert mod.last_number(raw)==2
    for case in (['F4old'] if revision==11 else ['F4a','F4b','F4c','F4d','F4e','F4main']):
        root=T5/('cl286_noise_controls_execution/c849'+case)
        assert not root.exists(),str(root)
        for continuation in (False,True):
            path=mod.bounded_evidence(root/'task','truth_run_01','20991231T235959.999999Z',False,continuation)
            longest=len(str(path))+len('/connections/'+'0'*24+'_nvidia-smi/connection_failure.json')
            rows.append(dict(property='native bounded_evidence',revision=revision,case=case,continuation=continuation,observed=longest,expected='<=240',path=str(path)))
            assert longest<=240
    sys.path.pop(0)
result=dict(passed=True,sources=sources,rows=rows,baseline_number=2,real_log_read=False,ssh_calls=0)
with (R/'records/DESKTOP_CONTROLS.json').open('x',encoding='utf-8') as f:json.dump(result,f,indent=2)
print(json.dumps(result,indent=2))
