"""Scan this Codex journal only. No new project reads except the named local scripts and outputs."""
import ast, re, json, sys
from pathlib import Path
from hashlib import sha256
H=Path(__file__).resolve().parent
def eq(key,x,y):
    print(key,'observed=',x,'expected=',y,flush=True)
    if x!=y:raise SystemExit(1)
def version(path):
    return sha256(path.read_bytes()).hexdigest()
log=H/"records"/"codex_links_r2.json"
eq("scanner",version(Path(__file__)),sys.argv[1])
eq("journal",version(log),sys.argv[2])
j=json.loads(log.read_bytes())
print(j['scope'])
eq("operations",len(j["ops"]),51)
events={k:[] for k in j["file"]}
cand=[]
for n,op in enumerate(j["ops"],1):
    tag="P%02d"%n
    cmd=op.get('cmd','')
    if cmd:
        if n==33:
            print(tag,op['tag'],'PRESERVED REFUSAL exit observed=',op['exit'],'expected=',0)
        else:
            eq(tag+" "+op["tag"]+" exit",op["exit"],0)
        for line in cmd.splitlines():
            if re.search(r'(?i)(?:^|\s|\||;)(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Copy-Item|rm|del|mv|rmdir|Stop-Process|Start-Process|kill|ssh|scp|sftp|curl|Invoke-WebRequest|Invoke-Command|iex|sudo|bash|wsl)\b|(?:^|\s)>{1,2}\s',line):
                cand.append((tag,line.split(" ")[0]))
    else:
        print(tag,'added files',op.get("add",[]))
    for k,(p,_) in j['file'].items():
        uses=[]
        if p in cmd:uses.append("visible")
        root=H if n>=38 else H.parent
        if any((root/name)==Path.cwd()/p for name in op.get('add',[])):uses.append("new")
        if int(k) in j['implicit'].get(str(n),[]):uses.append("bound")
        if int(k) in j['nestedWrites'].get(str(n),[]):uses.append("written")
        if int(k) in j['exec'].get(str(n),[]):uses.append("exec")
        if uses:events[k].append(tag+"="+",".join(uses))
print("Command line candidates",cand)
print("Unassigned file IDs",[k for k,v in events.items() if not v])
for i in (267,286,287,288,289,293,297,298,303,304,305,306):
    p,h=j["file"][str(i)]
    eq('C'+str(i),version(Path(p)),h)
    for node in ast.walk(ast.parse(Path(p).read_bytes())):
        if isinstance(node,ast.Call):
            f=ast.unparse(node.func)
            if f.rsplit(".",1)[-1] in ('open','unlink','mkdir','rename','rm','remove','replace','move','write','write_bytes','write_text','chmod','umask','system','run','kill','Popen','run_path','exec','eval','compile','listdir','deploy','printenv'):
                print('review','C'+str(i),node.lineno,f)
for i in (260,268,291,292,295,300,302,307,308,309,312,313):
    p,h=j["file"][str(i)]
    eq('record C'+str(i),version(Path(p)),h)
    data=Path(p).read_bytes()
    lines=data.decode("utf-16" if data.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()
    print("lines",i,len(lines),"paired",sum("observed=" in row and "expected=" in row for row in lines))
    for n,line in enumerate(lines,1):
        if line.startswith(('original ','self after','receipt self','wire observed','C1 archive','tree observed','earlier signature','I01 provenance','s06 manifest','s07 manifest','v2 line 401','C2 independent','C5 registered','STATIC CONTACT','INCREMENTAL LINKS','positive delivery','one process second','single-field join cases','synthetic provenance','origin path','observation mismatch','no business entries','RESULT:','R2 ONE CITATION','R2 STAGE ZERO','line 15:','INSTALLED SOURCE ONLY','ACCEPTED_CHECK')):
            print('landmark',i,n,line.split("observed")[0].strip())
    if i==313:
        print('raw case counts',sum(l.startswith('reject ') for l in lines),sum(l.startswith('boundary calls ') and 'observed= 0 expected= 0' in l for l in lines))
p,h=j['file']['281']
eq('prepare.py source',version(Path(p)),h)
for n,t in enumerate(Path(p).read_text('utf-8-sig').splitlines(),1):
    if 60<=n<=84 and any(x in t for x in ['candidate_manifest','len(man)','S03_INPUTS','manifest items','member count','24']):
        print('deployment list convention',n,t.strip())
out=H/"records"/"premises_links_r2.tsv"
with out.open("x",encoding="utf-8",newline="\n") as f:
    print("id","role","sections_if_different","operations","path","sha256",sep="\t",file=f)
    for k,(p,h) in j['file'].items():
        sections=[key for key,v in j['pre'].items() if int(k) in v]
        role='前提' if sections else ('工具' if int(k) in (5,267,288,293,297,298,305) else '背景')
        print('C'+k.zfill(2),role,','.join(sections) or '-', ' '.join(events[k]),p,h,sep="\t",file=f)
print("file rows",len(events),"premises",version(out))
print("No SSH execution or site observation recorded for this order. Scope ends at P51. Manual supplement covers scanning itself, final documentation, gate internals and tool operations. This is not an OS trace.")
eq("scanner",version(Path(__file__)),sys.argv[1])
eq("journal",version(log),sys.argv[2])
