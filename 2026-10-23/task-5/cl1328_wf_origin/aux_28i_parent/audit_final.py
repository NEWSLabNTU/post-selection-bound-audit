"""Codex administrative check. Sources and records only. No history search."""
from pathlib import Path
import hashlib
import json
import re

D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/"records"


def check(label, expected, actual):
    good=expected==actual
    print(label,"expected",repr(expected),"observed",repr(actual),
          "MATCH" if good else "HOLD",file=out,flush=True)
    if not good:
        raise SystemExit(2)


def verified(label,p,pin):
    data=p.read_bytes()
    check(label+" "+p.name,pin,hashlib.sha256(data).hexdigest())
    return data.decode('utf-8-sig')



def audit():
    s=json.loads(verified("工具 §5",R/"log.json","81eed4b192605f5adaf32a3db230ff8a0a65d6c68c93477dbdff0d5e90d8d102"))
    refs=json.loads(verified("工具 §5",R/"files.json","4922af47fee9c771f65181d256c79e0dac9e43076110caa1159ff2c1b99e2b30"))
    print(s["scope"],file=out)
    docs={i:verified(role,T/name,h) for i,(role,name,h) in enumerate(refs,1)}
    for before,after in s["ends"]:
        lines=docs[after].splitlines()
        check("draft "+str(before),"draft sha256 after fill: "+refs[before-1][2],lines[1])
        check("receipt "+str(after),"RESULT: PASS",lines[-1])
    lines=docs[2].splitlines()
    for row in docs[1].splitlines():
        if not re.match(r"^C[0-9]+ [|] ",row):continue
        key,kind,name,h=row.split(" | ")
        check(key+" administrative receipt only",1,lines.count(key+" "+kind+" "+str(T/name[3:])+" expected "+h+" | observed "+h+" | MATCH"))
    for name in s["outs"]:
        check(name+" terminal","RESULT: PASS",(R/name).read_text(encoding="utf8").splitlines()[-1])
    spec=s
    calls=s["calls"]
    check("sequence",list(range(1,17)),[r["n"] for r in calls])
    import ast
    check("public components",[[refs[j-1][1],refs[j-1][2]] for j in (30,20,21,22,23,24)],
          json.loads(docs[38])["code"])
    check("publication is inert",True,json.loads(docs[38])["never_issue_here"])
    check("initial locator failure seen",True,"LiteralPath" in docs[25] and "empty string" in docs[25])
    check("unrelated file contents",("blue","green","blue"),(docs[34],docs[35],docs[36]))
    check("real shell", "Codex A23 28I #13 first invocation, shell exit 0",docs[37].splitlines()[0])
    check("real interpreter",1,docs[37].splitlines().count("actual check exit=0"))
    check("raw transcript",True,docs[33].strip() in docs[37])
    check("16 independent refusals",16,docs[33].count("observed 'refused' MATCH"))
    for pos in (2,10,11,12,13): 
        check("logged command "+str(pos),pos,calls[pos-1]["n"])
    check("local children",["busy","done","leave","again"],
          [r.split()[2] for r in docs[33].splitlines() if r.startswith("local child ")])
    for idx,lines in ((30,[]),(31,[74])):
        tr=ast.parse(docs[idx])
        check("process use "+str(idx),lines,sorted(i.lineno for i in ast.walk(tr)
              if isinstance(i,ast.Call) and isinstance(i.func,ast.Attribute) and
              isinstance(i.func.value,ast.Name) and i.func.value.id=='subprocess'))
    check("test argv",True, "sys.executable, '-IB', '-X', 'utf8', str(D / 'check_boundary.py'), role" in docs[31])
    check("test does not call live entry",False,"receive(" in docs[31])
    destructive=re.compile(r'(?i)(?:^|[\s;&|{])((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    danger_py=re.compile(r'\b(?:os\.(?:system|remove|unlink|rename|replace|kill|chmod)|shutil\.(?:rmtree|move|copy)|subprocess\.|socket\.|requests\.|\.unlink\(|\.rmdir\()')
    for row in calls:
        n=row["n"]
        label=str(n)+" "+row["note"]
        cmd=spec["common"][:row['prefix']]+row["cmd"]
        check(label+" rc",spec["extra"].get(str(n),0),row['rc'])
        check(label+" shell commands",["Out-File"] if "-NoClobber" in cmd else [],destructive.findall(cmd))
        check(label+" exclusive file",'body' in row,"'CreateNew'" in cmd)
        if 'body' in row:
            txt=(D/row['body']).read_text(encoding='utf8')
            check(label+" creation placeholder",1,cmd.count('@@BODY@@'))
            if row['body'].endswith('.py'):
                check(label+" Python sensitive or process verbs",["subprocess.", "subprocess."] if row["body"]=="check_boundary.py" else [],danger_py.findall(txt))
            if row["body"].endswith(".ps1"):
                check(label+" executed PS helper verbs",[],destructive.findall(txt))
    print("Scan covers the listed shell commands and newly saved Python bodies separately. "
          "Also scans the executed PS helper. See manual annex for dynamic imports and local process use. "
          "Does not scan dependencies, interpreter internals, later record/gate tooling or other assignments.",
          file=out)
    print("RESULT: PASS",file=out)


if __name__=="__main__":
    with (R/"audit.txt").open("x",encoding="utf8",newline="\n") as out:
        audit()
