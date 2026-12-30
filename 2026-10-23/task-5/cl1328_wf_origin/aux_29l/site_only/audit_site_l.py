"""Static Codex command and dependency scan. No import of the target or its tests."""
import ast, hashlib, json, re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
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
    check('PS sequence',list(range(314,359)),[x['n'] for x in rows['calls']])
    command=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    py=[]
    for x in rows['calls']:
        n=x['n']
        pre=rows['common'][:x['prefix']]
        tag=str(n)+' '+x['note']
        cmd=x['cmd']
        check(tag+' prefix',True,len(pre)==x['prefix'] and pre.endswith(';'))
        check(tag+' retained exit',1 if n==340 else 0,x['rc'])
        check(tag+' command danger or SSH',[],command.findall(pre+cmd))
        check(tag+' unused variables',[],[q for q in re.findall(r'\$i(\d+)\b',cmd) if int(q)<=154])
        check(tag+' script body omitted only on exclusive creation','body' in x,"'CreateNew'" in cmd)
        py.extend((n,t) for t in re.findall(r'(?:^|;)\s*python\s+-IB -X utf8 "\$d/([^"]+)"',cmd))
        if 'body' in x:
            name=x['body']
            check(tag+' write',True,"$f=Join-Path $d '"+name+"'" in cmd and cmd.count('@@BODY@@')==1)
            body=files[name].removesuffix('\n')
            cmd=cmd.replace('@@BODY@@',body.replace('\n','\r\n') if x['cr'] else body)
        print('recorded PS after masking',n,sha((pre+cmd).encode()),file=o)
    check('direct script execution',[(319,'writer_l.py'),(325,'trace_l.py'),(329,'pointer_l.py'),(340,'verify_site_l.py'),(343,'diagnose_pair_l.py'),(350,'e_fmt/verify_pair_l.py'),(354,'packing_l.py')],py)
    risky={'remove','unlink','rename','rmdir','rmtree','kill','chmod','system','fork','posix_spawn','Popen','connect','sendto','bind','execv','truncate','run','call','startfile','move','copyfile','write_text','write_bytes'}
    for f,b in files.items():
        if not f.endswith('.py') or f in ('cells_g.py','b2_item4b_01.py','job_g.py'):
            continue
        calls=[node for node in ast.walk(ast.parse(b)) if isinstance(node,ast.Call)]
        check('direct process, destructive, network or overwrite API '+f,[],
              [(v.lineno,ast.unparse(v.func)) for v in calls if isinstance(v.func,ast.Attribute) and v.func.attr in risky])
        print('open or code load',f,[(v.lineno,ast.unparse(v.func)) for v in calls if
              ast.unparse(v.func).split('.')[-1] in ('read_bytes','read_text','open','exec','eval','compile','load','import_module')],file=o)
    print('Scope excludes native and system effects, dependencies of NumPy, old programs not imported, and report-tail tools. No SSH.',file=o)

with (R/'audit_site_l.txt').open('x',encoding='utf-8',newline='\n') as o:
    refs=json.loads(read(R/'refs_site_l.json','bc303632c3d76fad2fef19cea0124d90a59d63ac411ed5d4dad9cb164be1a0d5','tool refs'))
    log=json.loads(read(R/'calls_site_l1.json','0571974c9a93d8a677c469fdd91928cdde63badc0baf879ca48411b3a2eb1c87','tool PS1'))
    log['calls']+=json.loads(read(R/'calls_site_l2.json','3c91abf4922eb69aefce29a3724882bddff465a29da9f37020527e0b68f47b84','tool PS2'))['calls']
    files={}
    pins={}
    for i,f,h,tag in refs:
        data=read(T/f,h,tag+' C'+str(i)+' '+f)
        files[f.split('aux_29l/site_only/')[-1] if 'aux_29l/site_only/' in f else Path(f).name]=data
        pins[i]=h
    receipt=files['CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt'].splitlines()
    check('receipt header','draft sha256 after fill: '+pins[5200],receipt[1])
    check('receipt tail','RESULT: PASS',receipt[-1])
    for row in files['REVIEW_RELEASE_07.tsv'].splitlines()[:2]:
        s,h=row.split()
        p=Path('C:/Users/12254/.codex/skills')/s/'SKILL.md'
        read(p,h,'前提 §0 release07 '+s)
    import difflib
    change=''.join(difflib.unified_diff(files['verify_site_l.py'].splitlines(True),
        files['e_fmt/verify_pair_l.py'].splitlines(True),'verify_site_l.py','e_fmt/verify_pair_l.py',n=0))
    check('E exact diff',True,change==files['e_fmt/verify_pair_l.diff'])
    check('matches before fixture issue',True,files['e_fmt/records/verify_pair_l.txt'].startswith(files['records/verify_site_l.txt']))
    check('passed new route','MATCHES 65 PASS',files['e_fmt/records/verify_pair_l.txt'].splitlines()[-1])
    scan(log,files)
    print('RESULT: PASS',file=o)
print('29L audit PASS')
