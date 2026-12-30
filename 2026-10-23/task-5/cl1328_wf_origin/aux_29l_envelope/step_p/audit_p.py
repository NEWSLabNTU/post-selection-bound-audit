"""PC 29P role log only, no transcript, directory traversal or historical logs."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout, redirect_stderr
import re, ast, json, traceback, sys
D=Path(__file__).resolve().parent
T=D.parents[2]
R=D/'records'
def ck(name, observed, expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed != expected:
        raise ValueError(name)

def scan():
    base=(R/'base_p.tsv').read_bytes()
    ck('base',sha256(base).hexdigest(),'3786ab6202ac4c3bc0e0dc148847c5f942b7c01a5a03af10b2a5c278be0a65fe')
    refs={}
    for line in base.decode('utf-8').splitlines():
        role, key, file, h=line.split('\t')
        b=(T/file).read_bytes()
        ck(role+' '+key+' '+file,sha256(b).hexdigest(),h)
        refs[key]=(file,h)
    ck('inputs+skills+deliverables',len(refs),59+2+17)
    for x,y in ((7100,7101),(7023,7041),(7007,7032),(7102,7103),
                (7104,5412),(7110,7115),(7114,7116)):
        q=(T/refs[str(y)][0]).read_text(encoding='utf-8-sig').splitlines()
        ck('receipt '+str(y), (q[1],q[-1]),
           ('draft sha256 after fill: '+refs[str(x)][1], 'RESULT: PASS'))
    progs=[]
    slots={}
    for index in range(1,4):
        fragment=json.loads((R/('calls%d.json'%index)).read_text(encoding='utf-8'))
        common=fragment['common']
        for c in fragment['calls']:
            text=c['cmd']
            if 'body' in c:
                body=(D/c['body']).read_bytes()
                ck('new document '+str(c['n']),sha256(body).hexdigest(),c['sha'])
                if not c.get('literal'):
                    literal=body.decode('utf-8').rstrip('\n')
                    if c['cr']:
                        literal=literal.replace('\n','\r\n')
                    text=text.replace('@@BODY@@',literal)
                ck('exclusive write '+str(c['n']),"'CreateNew'" in text,True)
                text=text[:text.index("$buf=@'")]+'$buf=CONTENT'+text[text.rindex("'@; $bytes=")+2:]
            slots[c['n']]=c['rc']
            print('PS', c['n'], c['note'], 'rc', c['rc'])
            progs.append(common[:c['prefix']]+text)
    ck('PS range',list(slots),list(range(1,36)))
    ck('nonzero PS preserved',[(k,v) for k,v in slots.items() if v],[(8,1)])
    fix=(D/'tool_e/show_terms.ps1').read_text(encoding='utf-8').rstrip()
    ck('E original args',progs[7].count(' undefined;'),3)
    ck('E exact change only',fix,progs[7].replace(' undefined;',' ;'))
    ck('E single invocation',sum('& "$d/tool_e/show_terms.ps1"' in x for x in progs),1)
    ck('local Python commands',[i+1 for i,x in enumerate(progs) if re.search(r'(?i)(?:^|;)\s*python\b',x)],[31])
    ck('prebound before invocation', all(refs[str(i)][1] in progs[30].split('python -IB')[0]
       for i in (7207,7208,7209)),True)
    bad_cmd=re.compile(r'(?im)(?:^|[;{}|\n&])\s*(?:remove-item|clear-content|set-content|rm|erase|del|rmdir|rd|ren|move-item|mv|copy-item|cp|git|ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-command|start-process|stop-process|taskkill|kill|icacls|set-acl|chmod|sudo|bash|cmd|powershell|pwsh|iex|invoke-expression)\b|(?:^|\s)>>?\s')
    hits=[(i+1,t.group()) for i,p in enumerate(progs+[fix]) for t in bad_cmd.finditer(p)]
    ck('PS dangerous or transport commands incl E',hits,[])
    deny={'unlink','rmdir','remove','rmtree','system','kill','Popen','run','popen','rename','replace_file','connect','socket','urlopen','write_text','write_bytes','chmod','chown'}
    bad=[]
    for name in ('wf_a24_p.py','check_link_p.py'):
        tree=ast.parse((D/name).read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if not isinstance(node,ast.Call):
                continue
            f=getattr(node.func,'attr',getattr(node.func,'id',''))
            if f in deny:
                bad.append((name,node.lineno,f))
            if f=='open':
                print('Python open',name,node.lineno)
                if name!='check_link_p.py' or not node.args or getattr(node.args[0],'value',None)!='x':
                    bad.append((name,node.lineno,f))
    ck('new Python prohibited calls',bad,[])
    print('LIMIT PC PS 1..35 from current exec records plus extractor and two new Python sources. Excludes inert here-string contents as commands, transitive dependencies, external binaries, audit/tail. No external log accessed.')
    print('PASS PC AUDIT')

if __name__=='__main__':
    with (R/'audit_p.txt').open('x',encoding='utf-8',newline='\n') as s:
        with redirect_stdout(s), redirect_stderr(s):
            try: scan()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
