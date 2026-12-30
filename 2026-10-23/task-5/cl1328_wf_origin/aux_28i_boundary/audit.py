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
    s=json.loads(verified("工具 §5",R/"log.json","bc668fcdca4ee8fba2705e9047c36a3e2bd52f9df2d358087794b786476da852"))
    refs=json.loads(verified("工具 §5",R/"files.json","d2eaa01dd005482c5927fd26b0e2bbb9f6dc31bca8aca0556701f0bfbd0520b6"))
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
    check("sequence",list(range(1,10)),[r["n"] for r in calls])
    check("two genuine exits",2,(R/"raw_starts.txt").read_text(encoding="utf8").splitlines().count("real exit 0"))
    reported=(R/"checked.txt").read_text(encoding="utf8").splitlines()
    check("output lines",536,len(reported))
    check("new negative cases",20,sum(any(x.endswith("observed "+repr(code)) for code in ("SPENT","OVERLAP","UNCOVERED","TARGET_ORDER","SEED_GATE","CHUNK_SOURCE","CHUNK_STAMP","CHUNK_KEYS","WINNER","OUTSIDE_GROUP","INCOMPLETE","WEIGHT","TOP1","SHAPE","CHUNKS")) for x in reported))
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
                check(label+" Python destructive or network verbs",[],danger_py.findall(txt))
    print("Scan covers the listed shell commands and newly saved Python bodies separately. "
          "PowerShell text bodies are inert. See manual annex for dynamic imports and local process use. "
          "Does not scan dependencies, interpreter internals, later record/gate tooling or other assignments.",
          file=out)
    print("RESULT: PASS",file=out)


if __name__=="__main__":
    with (R/"audit.txt").open("x",encoding="utf8",newline="\n") as out:
        audit()
