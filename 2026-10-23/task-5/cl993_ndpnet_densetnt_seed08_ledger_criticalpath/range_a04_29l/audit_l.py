"""Scoped scan of this Codex operation log, with an explicit file-role inventory."""
from pathlib import Path
import ast
import hashlib
import json
import re

D = Path(__file__).resolve().parent
Z = D.parent / "aux_dt_29l_local0"
def check(item, got, want):
    print(item,"observed="+str(got),"expected="+str(want),flush=True)
    if got!=want:
        raise SystemExit(1)

raw=(D/"records/visible_l.json").read_bytes()
check("record",hashlib.sha256(raw).hexdigest(),"7581db367481ee9ca585350381fc7a2584cb20c8b1827c9c73c28063ffa73e43")
log=json.loads(raw)
print(log["source"])
check("entries",[e["n"] for e in log["operations"]],[1,"1a"]+list(range(2,23)))
check("first adapter failure",[e["n"] for e in log["operations"] if e["exit"]==1],[1])
rules=r"(?i)(?<![\w-])(?:rm|del|rd|erase|rmdir|unlink|mv|move|cp|copy|ren|rename|remove-item|move-item|copy-item|set-content|clear-content|out-file|rename-item|set-acl|icacls|chmod|chown|sudo|taskkill|stop-process|kill|pkill|shutdown|start-process|ssh|sftp|scp|rsync|curl|wget|invoke-webrequest|invoke-restmethod|invoke-command|invoke-expression|git\s+(?:clean|reset|push|restore|revert|checkout)|-force)(?![\w-])|::(?:delete|move|copy|writeall\w+|replace)\s*\(|(?<![0-9])>>?"
parts=list(log["prefixes"].items())+[(o["n"],o["cmd"]) for o in log["operations"]]
for p in ("records/first_command.txt","records/step0.ps1"):
    parts.append((p,(Z/p).read_text(encoding="utf8")))
for index,cmd in parts:
    check("shell "+str(index),re.findall(rules,cmd),[])
check("exclusive artifact writer","[IO.FileMode]::CreateNew" in log["prefixes"]["createOnly"],True)
check("literal bounded listings",[i for i,s in parts if "Get-ChildItem" in s],[5])
check("recursive listing",any("-Recurse" in s for _,s in parts),False)
check("registered Python invocations",[o["n"] for o in log["operations"] if "[localRunner]" in o["cmd"]],[21,22])
for name in ("dense_join_l.py","fixture_l.py","verify_l.py","basis_l.py"):
    node=ast.parse((D/name).read_text(encoding="utf8"))
    seen=[]
    for x in ast.walk(node):
        if isinstance(x,ast.Call):
            f=ast.unparse(x.func)
            if f.split(".")[-1] in {"open","write","write_bytes","write_text","remove","unlink","rmtree",
                 "rmdir","mkdir","rename","replace","chmod","chown","system","exec","eval","Popen","spawn",
                 "kill","start","urlopen","connect","send","push","setprofile","run"}:
                seen.append((x.lineno, f))
    print(name, "names requiring context", seen, flush=True)
    # All calls are listed above. In this new test, connect is the local pure join,
    # replace is dataclasses.replace and run is the local checker. setprofile observes
    # only this fresh interpreter and is reset in finally on each path.
    check("review "+name,[(i,f) for i,f in seen if not
          (name=="verify_l.py" and f in ("connect","replace","run","sys.setprofile")) and
          not (name=="dense_join_l.py" and f=="replace")],[])
print("Evidence roles: number identifies the supported handoff section.")
for role,scope,name in log["files"]:
    print(role,scope,name,sep="\t")
print("Nonrecursive file-name view only",log["dir_names_only"])
print("Absences",log["unavailable"])
print("Outside the cut",log["tail"])
print("No server commands or active study inputs. Static lexical/AST scan only.")
print("LOCAL SCAN PASS")
