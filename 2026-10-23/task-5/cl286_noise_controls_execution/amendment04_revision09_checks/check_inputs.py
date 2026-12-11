"""CL535 first check: only explicitly named authority and candidate files."""
from pathlib import Path
import hashlib,json,time,traceback
C=Path(__file__).resolve().parent;T=C.parent;W=T.parent;R=C/'records'
EXPECTED={
    'cl536_rulings_0025/RULING_CL286_RULE13_SCOPE.md':'51c63b986e17402a3bf50e492d81b4169ff20b689788c8df8c9254ea910760a7',
    'cl535_cl286_revision09/PROMPT_CL286_REVISION_09_RAW_GAINS.md':'83f47164aa93e097071182351ad628b958df5820cbae848750c46b5b00dd3c13',
    'cl535_cl286_revision09/RECOMMENDATION_RAW_GAINS_v4.md':'89084ce279cf167953ce5258ef94b9de52a0f03c1df8af5d89e6153db9a5e060',
    'cl529_cl286_raw_gains_screen/NOISE_CONTROLS_REGISTRATION_ADDENDUM_04_DRAFT_v0_1.md':'9760aaa09bce169b6024d9859ce17d73d30d4dd5e42b4aea9033be6a38f259ad',
    'cl530_rule13_application/NOTE_RULE13_APPLICATION.md':'7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d'
}
SOURCE={
    'cl286_roles.py':'98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d',
    'cl286_truth.py':'c3f83f217b4a0f490f94a15076addcdc7e0ee661f60dceef8f2349a5a97084f3',
    'cl286_controller.py':'b9c95f822a0aff00e7731a76083affd74e0c7f66ecbeaa43fafa8120b5e3cf2f',
    'cl286_analysis.py':'c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e',
    'cl286_constructed.py':'f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba',
    'cl286_preflight.py':'86f7af12dd702d8e36fc1297f6316014d99afc8d2c9729dcbcca30509587be85',
    'cl286_runtime.py':'d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f',
    'config.json':'09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03'
}
for name,value in SOURCE.items():EXPECTED['cl286_noise_controls_execution/amendment04_revision08_candidate/amendment04/'+name]=value
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(path,value):
    with path.open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
if __name__=='__main__':
    R.mkdir(exist_ok=False)
    before=sha(__file__)
    save(R/'input_check.before.json',dict(at=time.time(),script_sha256=before))
    rows=[];rc=1
    try:
        for name,expected in EXPECTED.items():
            path=W/name
            try:actual=sha(path);error=None
            except Exception as exc:actual=None;error=repr(exc)
            rows.append(dict(path=str(path),expected=expected,actual=actual,equal=actual==expected,error=error))
        save(R/'INPUT_SHA256_CHECK.json',dict(comparisons=rows,matched=sum(row['equal'] for row in rows),total=len(rows)))
        assert all(row['equal'] for row in rows),[row for row in rows if not row['equal']]
        rc=0
    finally:
        save(R/'input_check.after.json',dict(at=time.time(),rc=rc,script_sha256=sha(__file__),unchanged=before==sha(__file__)))
    result=dict(matched=len(rows),total=len(rows),script_unchanged=before==sha(__file__),records=str(R))
    save(R/'input_check.stdout.json',result)
    print(json.dumps(result))
