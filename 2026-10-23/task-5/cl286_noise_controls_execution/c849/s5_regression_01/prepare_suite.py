"""Prepare fresh S5 copies, and verify round-trip source identity and read/output roots."""
from pathlib import Path
import ast
import datetime
import difflib
import hashlib
import json
import re

here=Path(__file__).resolve().parent
base=here.parent.parent
workspace=base.parent
source=here.parent/"regression"
dest=here/"suite"
dest.mkdir()
records=dest/"records"
records.mkdir()
dispatch=workspace/"cl861_cl286_s4_gate/SUPPLEMENT_CL849_S5_LOCAL_REGRESSION.md"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def put(name,obj):
    with (dest/name).open("x", encoding="utf-8") as f:
        json.dump(obj,f,indent=2,ensure_ascii=False)

claims={}
for line in dispatch.read_text(encoding="utf-8").splitlines():
    m=re.fullmatch(r"(C\d+) \| (?:exec|sha) \| T5\\(.+) \| ([a-f0-9]{64})",line)
    if m:
        key,part,expected=m.groups()
        path=workspace/part.replace(chr(92),"/")
        assert sha(path)==expected,(key,path)
        claims[key]=path
assert len(claims)==19
assert dest==workspace/"cl286_noise_controls_execution/c849/s5_regression_01/suite"
linuxbase="/mnt/d/Codex/2026-10-23/task-5/cl286_noise_controls_execution"
identities={}
edits={}
def emit(key, pairs):
    src=claims[key]; text=src.read_text(encoding="utf-8"); revised=text
    for old,new in pairs:
        assert revised.count(old)==1,(key,old)
        revised=revised.replace(old,new)
    reversed_text=revised
    for old,new in reversed(pairs):reversed_text=reversed_text.replace(new,old,1)
    assert reversed_text==text,(key,"source reconstruction")
    name=src.name
    (dest/name).write_bytes(revised.encode())
    identities[key]={"source":str(src),"source_sha256":sha(src),"copy":name,"sha256":sha(dest/name)}
    (dest/(name+".diff")).write_bytes("".join(difflib.unified_diff(text.splitlines(True),revised.splitlines(True),str(src),name)).encode())
    before=[ast.dump(x) for x in ast.walk(ast.parse(text)) if isinstance(x,ast.Assert)]
    after=[ast.dump(x) for x in ast.walk(ast.parse(revised)) if isinstance(x,ast.Assert)]
    assert before==after
    edits[key]={"assertions_equal":True,"assertions":len(before),"reconstruction_equal":True}

B=("B=C.parent.parent","B=Path("+repr(linuxbase)+")")
BASE=("BASE=C.parent.parent","BASE=Path("+repr(linuxbase)+")")
observed="from identities import observe_modules"
emit("C04",[B]);emit("C05",[])
for key in ("C06","C07","C08"):
    old="    F.HERE=CODE;F.TASK=B;F.WORKSPACE=B.parent"
    emit(key,[B,(old,old+"\n    "+observed+"\n    observe_modules(C, R.name, F, CODE)")])
    (records/claims[key].stem).mkdir()
old="old_records=B/'amendment04_revision09_checks/records'"
emit("C09",[B,(old,observed+"\nobserve_modules(C, 'receipt_text', (v8,v9,new), None)\n"+old)])
for key,basechange,old in (("C12",BASE,"F.HERE=CODE;F.TASK=BASE;F.WORKSPACE=WORK"),("C13",B,"F.HERE=CODE;F.TASK=B;F.WORKSPACE=WORK")):
    emit(key,[basechange,(old,old+"\n"+observed+"\nobserve_modules(C, CASE.name, F, CODE)")])
(dest/"TEST_PLAN.json").write_bytes(claims["C11"].read_bytes())
identity_script = """import hashlib,json,os,sys
from pathlib import Path
def observe_modules(root,case,fixture,code):
    modules=list(fixture) if isinstance(fixture,tuple) else [fixture,fixture.T,fixture.A,sys.modules[fixture.Roles.__module__],sys.modules['cl286_runtime']]
    rows=[]
    for module in modules:
        path=Path(module.__file__).resolve()
        expected=(code/path.name).resolve() if code is not None and module is not fixture else None
        rows.append(dict(name=module.__name__,path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),expected_path=str(expected) if expected else None))
    record=dict(pid=os.getpid(),argv=sys.argv,executable=sys.executable,case=case,modules=rows)
    with (root/'records'/('modules_'+case+'_'+str(os.getpid())+'.jsonl')).open('a',encoding='utf8') as stream: stream.write(json.dumps(record)+'\\n')
    for row in rows:
        if row['expected_path'] and row['path']!=row['expected_path']:raise RuntimeError('unexpected source path '+str(row))
"""
(dest/"identities.py").write_bytes(identity_script.encode())
versions={"rev07":"amendment04","rev08":"amendment04_revision08_candidate/amendment04",
          "rev09":"amendment04_revision09_candidate_r1/amendment04","rev10":"amendment04_revision10_candidate/amendment04",
          "rev11":"amendment04_revision11_candidate/amendment04","rev12":"amendment04_revision12_candidate/amendment04"}
for rel in versions.values():
    for name in ("cl286_truth.py","cl286_roles.py","cl286_runtime.py","cl286_analysis.py"):
        assert (base/rel/name).is_file(),(rel,name)
fixtures=base/"amendment04_revision08_checks/test_sources"
dependencies=[fixtures/n for n in ("fixture_original.py","fixture_distinct_scorers.py","acceptance.py","test_support.py")]
dependencies += [base/rel/n for rel in versions.values() for n in ("cl286_truth.py","cl286_runtime.py","cl286_roles.py","cl286_analysis.py")]
put("location_checks.json",dict(before_after=edits,versions=versions,write_root=str(dest),read_root=str(base),
                               dependency_pins={str(p.relative_to(workspace)).replace(chr(92),"/"):sha(p) for p in dependencies}))
put("copies.json",identities)
plan={"source":"S5 §§2,5,6; original C11 unchanged; all original assertions byte-restorable by reversing the saved location/observation diffs.",
      "order":[claims[k].name for k in ("C04","C06","C07","C08","C05","C09")],
      "command":"wsl.exe -e /usr/bin/python3 -B cl286_noise_controls_execution/c849/s5_regression_01/run_remaining.py",
      "outputs":"suite/records for raw streams, observations, counts and digests; suite/matrix_cases and suite/fault_cases for originals.",
      "positive_negative":[["C04,C12","Each listed fixture/version follows its frozen success or rev07/distinct failure predicate","Unexpected order, missing/extra role, changed reduction, or no historical required stop fails."],
      ["C06–C08","Original 15 payload byte comparisons, old exempt fields only, and continuation without reopening or rewriting","Any single payload difference, non-exempt report field, mtime change, or worker/journal reentry fails."],
      ["C05,C13","Seven original faults return their specific status, continued next role where specified, and evidence","A wrong classification or successful write under an injected failure fails."],
      ["C09","Original A/B/C receipt wording requirements","One unexpected phrase or one missing identity token fails."],
      ["C01,C18","Original S4, child exit and journal are credited separately by HQ; no rerun in S5","A changed input or receipt prevents credit."]],
      "prerequisite":"Positive root-parity disposition from HQ before execution; supported permission must be obtained; first mismatch stops without retry."}
put("PLAN.json",plan)
pin_files=[dest/n for n in [*plan["order"],"local_matrix_case.py","local_fault_case.py","identities.py","location_checks.json","copies.json","TEST_PLAN.json","PLAN.json"]]+[here/"run_remaining.py",Path(__file__).resolve()]
put("BEFORE.json",{"at":datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "files":{p.relative_to(here).as_posix():sha(p) for p in pin_files}})
print("S5 PLAN",sha(dest/"PLAN.json"),"BEFORE",sha(dest/"BEFORE.json"),"C04–C13",edits)
