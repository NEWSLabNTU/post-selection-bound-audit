"""Static Codex command and dependency scan. No import of the target or its tests."""
import ast, hashlib, json, re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
R=D/'records'

def check(label, want, got):
    print(label,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got: raise SystemExit(2)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def read(p,h,tag):
    b=p.read_bytes()
    check(tag,h,sha(b))
    return b.decode('utf-8-sig')

def scan(rows, files):
    print(rows['scope'],file=o)
    check('PS sequence',list(range(369,391)),[x['n'] for x in rows['calls']])
    command=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    py=[]
    for x in rows['calls']:
        n=x['n']
        pre=rows['common'][:x['prefix']]
        tag=str(n)+' '+x['note']
        cmd=x['cmd']
        check(tag+' prefix',True,len(pre)==x['prefix'] and pre.endswith(';'))
        check(tag+' retained exit',0,x['rc'])
        check(tag+' command danger or SSH',[],command.findall(pre+cmd))
        check(tag+' undeclared old bindings',[],[q for q in re.findall(r'\$i(\d+)\b',cmd) if int(q)<=154])
        check(tag+' script body omitted only on exclusive creation','body' in x,"'CreateNew'" in cmd)
        py.extend((n,t) for t in re.findall(r'(?:^|;)\s*python\s+-IB -X utf8 "\$d/([^"]+)"',cmd))
        if 'body' in x:
            name=x['body']
            check(tag+' write',True,"$f=Join-Path $d '"+name+"'" in cmd and cmd.count('@@BODY@@')==1)
            body=files[name].removesuffix('\n')
            cmd=cmd.replace('@@BODY@@',body.replace('\n','\r\n') if x['cr'] else body)
        print('recorded PS after masking',n,sha((pre+cmd).encode()),file=o)
    check('direct script execution',[(382,'assemble_wf01.py'),(388,'validate_wf01.py')],py)
    risky={'remove','unlink','rename','rmdir','rmtree','kill','chmod','system','fork','posix_spawn','Popen','connect','sendto','bind','execv','truncate','run','call','startfile','move','copyfile','write_text','write_bytes'}
    for f,b in files.items():
        if not f.endswith('.py'):continue
        calls=[node for node in ast.walk(ast.parse(b)) if isinstance(node,ast.Call)]
        seen=[(v.lineno,ast.unparse(v.func)) for v in calls if isinstance(v.func,ast.Attribute) and v.func.attr in risky]
        print('process, destructive, network or overwrite inventory',f,seen,file=o)
        print('open or code load',f,[(v.lineno,ast.unparse(v.func)) for v in calls if
              ast.unparse(v.func).split('.')[-1] in ('read_bytes','read_text','open','exec','eval','compile','load','import_module','fdopen','write')],file=o)
        if f in ('site_wf01.py','assemble_wf01.py','validate_wf01.py','receive_wf01.py'):
            check('direct dangerous operation '+f,[],[(i,k) for i,k in seen if k!='subprocess.run'])
            proc=[v for v in calls if ast.unparse(v.func)=='subprocess.run']
            check('subprocess sites '+f,int(f in ('validate_wf01.py','receive_wf01.py')),len(proc))
            if proc:
                args=proc[0].args[0]
                print('subprocess call',f,proc[0].lineno,ast.unparse(args),file=o)
                if f=='validate_wf01.py':
                    check('syntactic check only',['--noprofile','--norc','-n','-s'],ast.literal_eval(args)[1:])
                else:
                    print('Only accept() used in virtual tests. one() is a dormant restricted dispatch entry.',file=o)
    shell=files['request_wf01.sh'].splitlines()
    print('unexecuted shell structural command inventory, embedded module bytes scanned separately',file=o)
    for n,line in enumerate(shell,1):
        if line and line==line.lstrip() and not line.startswith(('modules=','root,')):
            print(n,line.split()[0].split('=')[0],file=o)
    print('Scope excludes native and system effects, dependencies of NumPy, old programs not imported, and report-tail tools. No SSH.',file=o)

with (R/'audit_wf01.txt').open('x',encoding='utf-8',newline='\n') as o:
    refs=json.loads(read(R/'refs_wf01.json','75291eacddd9b3f6bbc870455f26a64435becb01b5a41199899e4404f5927e85','tool refs'))
    log=json.loads(read(R/'calls_wf01.json','8af755975963e005357cab3be4d936ebff2b0dea2da95b4c785f8b5a7ee6ce5b','tool PS'))
    files={}
    pins={}
    for i,f,h,tag in refs:
        data=read(T/f,h,tag+' C'+str(i)+' '+f)
        files[f.split('aux_29l_envelope/')[-1] if 'aux_29l_envelope/' in f else Path(f).name]=data
        pins[i]=h
    receipt=files['CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt'].splitlines()
    check('receipt header','draft sha256 after fill: '+pins[5200],receipt[1])
    check('receipt tail','RESULT: PASS',receipt[-1])
    for row in files['REVIEW_RELEASE_07.tsv'].splitlines()[:2]:
        s,h=row.split()
        p=Path('C:/Users/12254/.codex/skills')/s/'SKILL.md'
        read(p,h,'前提 §0 release07 '+s)
    check('assembly retained','RESULT: PASS',files['records/assemble_wf01.txt'].splitlines()[-1])
    check('validation retained','MATCHES 58 PASS',files['records/validate_wf01.txt'].splitlines()[-1])
    scan(log,files)
    print('RESULT: PASS',file=o)
print('29L WF01 audit PASS')
