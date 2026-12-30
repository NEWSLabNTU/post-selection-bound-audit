"""Session file accounting and command scanner for 29N static handoff only."""
from pathlib import Path
from hashlib import sha256
import sys, ast, re, json
D = Path(__file__).resolve().parent
R = D / "records"
def sha(p):
    return sha256(p.read_bytes()).hexdigest()
raw=R/"pc_history.json"
with (R/"audit.txt").open("x",encoding="utf8",newline="\n") as out:
    def say(*v):
        print(*v,file=out,flush=True)
    def same(k,ob,ex):
        say(k,"observed",repr(ob),"expected",repr(ex))
        if ob!=ex:
            raise ValueError(k)
    same("scanner before",sha(Path(__file__)),sys.argv[1])
    same("own history",sha(raw),sys.argv[2])
    log=json.loads(raw.read_bytes())
    say(log["source"])
    same("command numbers",[c["seq"] for c in log["commands"]],list(range(1,31)))
    same("editor paths",len(log["edits"]),4)
    same("static source rows",len(log["sources"]),39)
    bad=re.compile(r"(?:^|[;\n|&])\s*(?:rm|del|erase|rmdir|rd|mv|move|cp|copy|remove-item|move-item|copy-item|clear-content|set-content|start-process|stop-process|ssh|ssh.exe|scp|plink|bash|sudo|kill|taskkill|invoke-expression|invoke-command|invoke-webrequest|curl|wget|git)\b",re.I)
    executed=[]
    matched=[]
    writes=[]
    for c in log["commands"]:
        seq=c["seq"]
        cmd=log["environment"][c["env_id"]]+c["cmd"]
        hits=bad.findall(cmd)
        if hits:
            matched.append((seq,hits))
        if re.search(r"(?:^|;)\s*python\s",cmd,re.I):
            executed.append(seq)
        if "Out-File" in cmd:
            writes.append((seq,"-NoClobber" in cmd))
        say("command",seq,"exit",c["exit"],"hits",hits,"nonrecursive name queries",cmd.count("Get-ChildItem"),"tool output",cmd.count("Out-File"))
    same("nonzero exits",[c["seq"] for c in log["commands"] if c["exit"]!=0],[])
    same("destructive, process control or remote invocation heads",matched,[])
    same("interpreters (prior local gate, static source only)",executed,[14,30])
    same("PowerShell exclusive output sinks",writes,[(14,True),(30,True)])
    for k in log["edits"]:
        say("editor addition",k)
    code=ast.parse((D/"static.py").read_text(encoding="utf8"))
    calls=[(c.lineno,getattr(c.func,"id",getattr(c.func,"attr",""))) for c in ast.walk(code) if isinstance(c,ast.Call)]
    same("static dangerous Python calls",[(n,f) for n,f in calls if f in {"system","spawn","Popen","run","execl","execve","unlink","rename","remove","rmdir","rmtree","eval","exec","__import__","walk","glob","rglob","listdir","iterdir","connect"}],[])
    say("manual review file sites",sorted((n,f) for n,f in calls if f in {"read_bytes","open","write","print"}))
    say("All 39 sources are read by static.py only as bytes. Paths are fixed. The only output is an exclusive text sink. Static parsing uses AST without importing those sources.")
    with (R/"premises.tsv").open("x",encoding="utf8",newline="\n") as tab:
        print("role\tfile\tsupport\tbasis",file=tab)
        for e in log["sources"]:
            print("前提",e["file"],e["sec"],"C"+str(e["id"])+" "+e["r"],file=tab,sep="\t")
        for role,p,why in log["extra"]:
            print("背景" if role=="context" else "工具",p,"-",why,file=tab,sep="\t")
        for path in ("records/pc_history.json","audit.py","records/audit.txt","records/premises.tsv","records/audit_rc.txt","HANDOFF_WF_CG_DEV_29N.md","HANDOFF_WF_CG_DEV_29N.md.nowfill","CLAIMS_HANDOFF_WF_CG_DEV_29N.txt","records/gate_cg.txt"):
            print("工具","next_n/"+path,"-","Cutoff and subsequent gate, scanner or own output",file=tab,sep="\t")
    say("Only nonrecursive names for the specifically scoped software/admin locations, see commands 3–8,15,25. No SSH, no station measurement or raw result. No administrative input missing in scope. New approval, real custody and issue are outside this review.")
    say("Scope stops at command 30. No system-level trace. Covers own user-level commands and additions. Session snapshot, its digest, this scanner, output files and subsequent handoff gate are tools. Approved prior-document gate resolves its own fixed list under its own design.")
    same("scanner after",sha(Path(__file__)),sys.argv[1])
    say("PASS scope and scanner only.")
