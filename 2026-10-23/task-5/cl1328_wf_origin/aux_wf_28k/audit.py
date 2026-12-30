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
    s=json.loads(verified("工具 §5",R/"log.json","4b1494d5ddfe738abea49dc14f27df34ce9a56c18a476c37d75b4fe0282dcf29"))
    refs=json.loads(verified("工具 §5",R/"files.json","63480823e35c0e0737aa9ba8c60df4f21615d743223cfd2ed89c83790fb49322"))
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
    check("sequence",list(range(1,26)),[r["n"] for r in calls])
    for name in ('research-core','research-analysis'):
        expected=next(row.split()[1] for row in docs[5].splitlines() if row.startswith(name+' '))
        f=Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'
        check(name+" 07",expected,hashlib.sha256(f.read_bytes()).hexdigest())
    check("dispatch rows",23,len(re.findall(r'^C\d+ \| ',docs[1],re.M)))
    hand=(R/'checked.txt').read_text(encoding='utf8').splitlines()
    check("paper comparisons including four pins",47,sum(x.endswith(" MATCH") for x in hand))
    check("expected distinct refusal cases",26,sum(x.startswith('refusal ') for x in hand))
    lines=(R/'outer.txt').read_text(encoding='utf8').splitlines()
    check("actual script exit",1,lines.count("exit=0"))
    for file in ("check28k.py","PLAN_K.txt","wire28k.py","bridge28k.py"):
        h=hashlib.sha256((D/file).read_bytes()).hexdigest()
        check(file+" before and after",2,sum(x.endswith('/'+file+' '+h) for x in lines))
    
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
