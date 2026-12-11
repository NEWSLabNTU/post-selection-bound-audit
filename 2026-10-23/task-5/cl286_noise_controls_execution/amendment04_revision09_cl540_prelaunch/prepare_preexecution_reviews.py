"""Save review corrections before any P13 parser/P5 test has run.

No result has been observed for these checks. Keep the original drafts. Correct
the parser's nullable launch field, and run P5 inside the unchanged RunSession
so its required failed terminal state is directly evidenced. No expectation is
relaxed. Clean up an unused branch in the P5 runner; behavior stays identical.
"""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records'
changes=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def revised(oldname,newname,pairs,reason):
    old=C/oldname;text=old.read_text(encoding='utf-8')
    for a,b in pairs:
        assert text.count(a)==1,(oldname,a,text.count(a));text=text.replace(a,b)
    compile(text,str(C/newname),'exec')
    with (C/newname).open('x',encoding='utf-8',newline='\n') as f:f.write(text)
    changes.append(dict(source=str(old),source_sha256=sha(old),new=str(C/newname),new_sha256=sha(C/newname),reason=reason,executed_before_revision=False))
revised('parse_p13.py','parse_p13_r1.py',[("values[0].get('launch',{}).get('request')","(values[0].get('launch') or {}).get('request')")],'A starting snapshot can have launch:null; do not call .get on None; measurement definitions unchanged.')
revised('p5_remote_case.py','p5_remote_case_r1.py',[("    try:B.original_run(auth,run,journal,create_roles=FailingRoles)","    cfg=json.loads((ROOT/'amendment04/config.json').read_bytes())\n    try:\n        with T.RunSession(auth,cfg,'truth_run_01',False) as session:\n            B.original_run(auth,run,journal,create_roles=FailingRoles,session=session)"),("    assert tuple(sys.path)==BASELINE","    assert T.load(run/'terminal.json')['status']=='failed'\n    assert tuple(sys.path)==BASELINE"),("checks=6)","checks=7)")],'Observe failed terminal through original RunSession in addition to exception and STOP_REPORT.')
revised('prepare_p5.py','prepare_p5_r1.py',[("members['production_config.json']=(code/'config.json').read_bytes()","members['production_config.json']=(code/'config.json').read_bytes()\nmembers['p5_remote_case.py']=(C/'p5_remote_case_r1.py').read_bytes()")],'Upload the saved P5 RunSession wrapper under its declared remote entry name; hash records identify actual bytes.')
revised('run_p5.py','run_p5_r1.py',[("dict(at=time.time(),rc=rc,scripts=after,unchanged=before==after) if False else dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after)","dict(at=time.time(),rc=rc,scripts=after,unchanged=scripts==after)")],'Remove unexecuted dead expression; runner behavior and comparisons unchanged.')
with (R/'PREEXECUTION_REVIEW_CORRECTIONS.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),changes=changes,script_sha256=sha(Path(__file__))),f,indent=2)
print(json.dumps(dict(saved_new_drafts=len(changes),tests_run=0)))
