"""Consolidate final synthetic checks and per-process traces; run with the same Linux Python 3.10."""
import ast
from collections import Counter, defaultdict
import dis
import json
from pathlib import Path
import types

OUT=Path(__file__).resolve().parent
TASK=OUT.parent
RUN=TASK/"amendment01_work/final"
PKG=TASK/"amendment01"

def write(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")

def ranges(values):
    groups=[]
    for n in sorted(set(values)):
        if groups and groups[-1][-1]+1 == n:
            groups[-1].append(n)
        else:
            groups.append([n])
    return ", ".join(str(g[0]) if len(g)==1 else f"{g[0]}–{g[-1]}" for g in groups) or "—"

def byte_lines(co):
    result=set(n for _,n in dis.findlinestarts(co) if n>0)
    for obj in co.co_consts:
        if isinstance(obj,types.CodeType):
            result.update(byte_lines(obj))
    return result

def inventory(tree):
    out=[]
    def visit(node, prefix):
        for child in ast.iter_child_nodes(node):
            p=prefix
            if isinstance(child,(ast.FunctionDef,ast.ClassDef)):
                p=prefix+child.name+"."
                out.append((p[:-1],child.lineno,child.end_lineno))
            visit(child,p)
    visit(tree,"")
    return out

def why(file, line, source):
    t=source[line-1].strip()
    if file=="cl286_controller.py":
        if line<37:
            return "The temporary Windows journal had one writer and a valid handle. Lock contention and native errors were not injected."
        if line<65:
            return "The disposable journal had a valid numbered heading."
        return "The desktop CLI invokes SSH, the authoritative journal and the real report. The tests call the appender, wire protocol and run entry independently."
    if file=="cl286_truth.py":
        if line>=235:
            return "Deployment-only boundary. Command-line setup and real SSH/stdin dispatch use independent freeze and input hashes."
        if 143<=line<=145:
            return "Synthetic roles select the in-memory factory and fixture paths."
        if line>72 and line<94:
            return "The synthetic handles closed successfully; no underlying close/receipt write failure was induced."
    if file=="cl286_runtime.py" and 87<=line<=94:
        return "Synthetic launch authenticates a fixture copy and separately tests a shadowed import. Production package-path equality requires deployment layout."
    if file=="cl286_constructed.py" and line>=375:
        return "Constructed checks completed without a harness exception."
    if t.startswith(("raise ","return None","return {'point': None","errors.append","raise(")):
        return "The relevant fixture did not trigger this separate exit: "+t.replace("|","\\|")
    if "except " in t or "Error" in t:
        return "This exception/diagnostic branch was not injected: "+t.replace("|","\\|")
    return "No final fixture reached this line: "+t.replace("|","\\|")

parts=[json.loads(p.read_text(encoding="utf-8")) for p in
       (RUN/"group1/results.json",RUN/"group2/results.json",OUT/"WINDOWS_JOURNAL.json",OUT/"GUARD_PROBES.json",
        RUN/"stop1/results.json",RUN/"stop2/results.json",RUN/"stop3/results.json")]
assert all(p["passed"] and not p["exceptions"] for p in parts)
checks=[]
for p in parts:
    for row in p["checks"]:
        assert row["ok"]
        checks.append(dict(id=len(checks)+1,case=row["case"],name=row.get("check",row.get("name")),
                           expected=row.get("want",row.get("expected")),observed=row.get("got",row.get("actual")),passed=True))
bycase=defaultdict(list)
for row in checks:
    bycase[row["case"]].append(row["id"])
assert len(bycase)==17, list(bycase)
write(OUT/"ACCEPTANCE.json",dict(passed=True,exceptions=[],counts={k:len(v) for k,v in bycase.items()},checks=checks))
write(OUT/"STOP_EVIDENCE.json",[r for part in parts for r in part.get("records",[])])
traces=defaultdict(lambda:defaultdict(lambda:[set(),set()]))
for trace in sorted(RUN.glob("**/trace/*.json")):
    for file,case,lines,edges in json.loads(trace.read_text(encoding="utf-8")):
        traces[file][case][0].update(lines)
        traces[file][case][1].update(tuple(edge) for edge in edges)
files={}
md=["# Executed lines, branches and assertions", "",
    "The six modules below contain the successor production code and the revised seventh-gate entry. Counts cover their entire files, including inherited lines. The function table maps line events to named cases. Each case maps to numbered expected and observed assertions in ACCEPTANCE.json. The JSON companion retains per-case executed lines and transitions, including conditional and loop headers. A transition is a Python line event within a frame. Same-line expressions can have identical line events for different outcomes; use the named oracle assertions for those predicates.", "",
    "| Case | Assertion IDs | Passed |","|---|---|---:|"]
for case,ids in bycase.items():
    md.append(f"| {case} | {ranges(ids)} | {len(ids)} |")
md+=["","Import-time events use the startup label. Module loading alone gives a def statement a line hit. The function table lists cases reaching the body. Functions with no body hits are marked explicitly.",""]
for file,case_data in sorted(traces.items()):
    source=(PKG/file).read_text(encoding="utf-8")
    source_lines=source.splitlines()
    tree=ast.parse(source)
    executable=byte_lines(compile(source,file,"exec"))
    seen=set.union(*(x[0] for x in case_data.values()))
    missing=sorted(executable-seen)
    funcs=inventory(tree)
    def owner(line):
        return next((n for n,start,end in reversed(funcs) if start<=line<=end),"<module>")
    reasons={l:why(file,l,source_lines) for l in missing}
    data={k:dict(lines=sorted(x[0]),transitions=sorted(x[1]),assertion_ids=bycase.get(k,[])) for k,x in case_data.items()}
    conditions={}
    for node in ast.walk(tree):
        if isinstance(node,(ast.If,ast.For,ast.While,ast.IfExp,ast.comprehension)) and hasattr(node,"lineno"):
            num=node.lineno
            conditions[str(num)]={k:sorted(b for a,b in edges if a==num) for k,(_,edges) in case_data.items() if any(a==num for a,b in edges)}
    files[file]=dict(executable=sorted(executable),observed=sorted(executable & seen),unexecuted=missing,reasons=reasons,
                     functions=funcs,by_case=data,decision_line_transitions=conditions)
    md.extend([f"## {file}","",f"{len(executable & seen)} of {len(executable)} executable lines observed. Unexecuted lines: {ranges(missing)}.",
               "","| Function | Lines | Cases reaching its body |","|---|---|---|"])
    for name,start,end in funcs:
        cases=[case for case,(hit,_) in case_data.items() if any(start<n<=end and owner(n)==name for n in hit)]
        md.append(f"| {name} | {start}–{end} | {', '.join(sorted(cases)) or 'No direct body hit'} |")
    md+=["","| Unexecuted lines | Reason or untriggered condition |","|---|---|"]
    groups=defaultdict(list)
    for line,note in reasons.items():
        groups[note].append(line)
    for note,nums in groups.items():
        md.append(f"| {ranges(nums)} | {note} |")
    md.append("")
write(OUT/"LINE_AND_BRANCH_EVIDENCE.json",files)
(OUT/"COVERAGE.md").write_text("\n".join(md)+"\n",encoding="utf-8")
print(len(checks),len(bycase),[(f,len(v["observed"]),len(v["executable"])) for f,v in files.items()])
