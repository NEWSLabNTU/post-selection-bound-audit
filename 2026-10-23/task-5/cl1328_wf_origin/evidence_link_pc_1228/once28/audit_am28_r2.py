"""PC-only request equality and source/command audit. No wrapper calls or number scan."""
from pathlib import Path
import ast,re,hashlib,difflib
d=Path(__file__).resolve().parent
r=d/'records'
def check(k,a,b):
    print(k,'expected',a,'observed',b,file=f,flush=True)
    if type(a)!=type(b) or a!=b:raise SystemExit(2)
def fetch(p,expect):
    b=p.read_bytes()
    check(p.name,expect,hashlib.sha256(b).hexdigest())
    return b
with (r/'audit_am28_r2.txt').open('x',encoding='utf8',newline='\n') as f:
    expected=fetch(d/'admin_once.sh','600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622')
    txt=(Path.cwd()/'cl131_post_seed2_tools/phase_b/ssh_log/12757_10.4.42.241/request.txt').read_bytes()
    check('new #12757 stored exact original Windows text as C1925 L43',True,txt==expected.replace(b'\n',b'\r\n'))
    print('original PC request (one authorized new log only) lines 1 to',len(txt.splitlines()),file=f)
    old=fetch(d/'identity_live_r3.py','cab9fe05e161a3fecf8ec07a36cf94eaedef8c2307c1d0eba6eefed257754e21').decode()
    new=fetch(d/'identity_live_am28_r2.py','19c95cadfde84949af494adeada5e8c4bda61bbb2e9dca88bfe5847504faced3').decode()
    actions=fetch(r/'commands_am28_r2.tsv','28a2b454053d54e1870e85e355a9583aecc492c4d0101b9f1142d22f0b8dcafd').decode()
    key=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|set-acl|icacls|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message|nvidia-smi|CreateNew|Get-ChildItem)(?=\s|\(|$|\x27|\x22|,|;)')
    seq=[];bad=[]
    for name,s in (('commands',actions),('fresh',new),('administrative request',expected.decode())):
        for i,line in enumerate(s.splitlines(),1):
            if name=='commands' and re.match(r'^x[0-9]+\t',line):
                idx,rc,kind,cmd=line.split('\t',3)
                seq.append(int(idx[1:]))
                if rc!='0':bad.append(idx)
            for hit in key.finditer(line):print('keyword',name,i,hit.group(),file=f)
    for node in ast.walk(ast.parse(new)):
        if not isinstance(node,ast.Call):continue
        fn=getattr(node.func,'attr',getattr(node.func,'id',''))
        if fn in ('run','Popen','exec','eval','open','write_bytes','write_text','replace','system','remove','unlink','rmdir','iterdir','kill','rename','chmod','mkdir'):
            print('inspect',node.lineno,fn,file=f)
    check('covered commands',list(range(14,26)),seq)
    check('nonzero',[],bad)
    print('Scope excludes legacy log content, closed sessions, OS internals, this audit and gate authorship. Review original wrapper separately.',file=f)
    for line in difflib.unified_diff(old.splitlines(),new.splitlines(),fromfile='used former local supervisor',tofile='used AM28r2 local supervisor',n=0,lineterm=''):print(line,file=f)
