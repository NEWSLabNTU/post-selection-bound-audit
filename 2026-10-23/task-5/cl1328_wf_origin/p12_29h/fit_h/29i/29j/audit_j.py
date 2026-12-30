"""PC29J. Codex PowerShell chronology, named source references and predecessor evidence.
No walking directories and no invocation of the programs examined. Keep prior HOLD intact.
"""
import ast,hashlib,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'
FIXED={"calls_j1.json":"91cd14ffac009c786bd56afccc27365b8a97e7367b4aa9df63a3b7c800a2c7f6","calls_j2.json":"1fb101803b26d0d4b965109f504abc314008af0e6d11f57da4422547431e767b","calls_j3.json":"b50a6d7c9c9558edfcc8c9918b411353a289f79780cbade0e17ff3e90fd379dc","refs_j.json":"009cd9fc0202e21327bc79a17672970123e0f09274a0504f9c03b2b1ffa374db"}

def ck(label,expected,actual):
    eq=actual==expected
    print(label,'expected',expected,'observed',actual,'MATCH' if eq else 'HOLD',file=o,flush=True)
    if not eq:raise SystemExit(2)
def digest(b):return hashlib.sha256(b).hexdigest()
def checked(f,expected,label):
    data=f.read_bytes()
    ck(label+' '+str(f.relative_to(T) if T in f.parents else f.name),expected,digest(data))
    return data
def local(name):
    return json.loads(checked(R/name,FIXED[name],'工具 §4'))
def static_calls(lines,name):
    return sorted(a.lineno for a in ast.walk(ast.parse('\n'.join(lines))) if
                  isinstance(a,ast.Call) and ast.unparse(a.func)==name)
def python_calls(rows):
    return [(row['n'],p) for row in rows for p in re.findall(
        r'(?:^|;)\s*python\s+-(?:IB|B) -X utf8 "(?:\$d/)?([^"]+)"',row['cmd'])]

def prior(lines):
    # Preserve the old finding including old condition and actual. Do not re-execute old tests.
    log=[row for j in range(143,147) for row in json.loads('\n'.join(lines[j]))['calls']]
    ck('old recorded command domain',list(range(114,183)),[x['n'] for x in log])
    ck('old recorded direct Python commands',[
      (118,'cl958_reviewer_tools_v6/r3/commit_gate.py'),
      (119,'cl834_reviewer_dispatch_conflict_check/handover_digest.py'),
      (135,'writers.py'),(143,'config_chain.py'),(150,'accept_first.py'),
      (155,'size_i.py'),(178,'accept_c4513.py')],python_calls(log))
    ck('old draft creation only',[(166,'accept_owner.py',True)],
       [(r['n'],r.get('body'),"'CreateNew'" in r['cmd']) for r in log if 'accept_owner.py' in r['cmd']])
    ck('old draft invocation in this PS interval',[],
       [r['n'] for r in log if 'accept_owner.py' in r['cmd'] and re.search(r'(?:^|;)\s*python\s',r['cmd'])])
    ck('original refusal preserved verbatim',["destructive and network Python calls accept_owner.py expected [] observed ['subprocess.Popen'] HOLD"],lines[138][-1:])
    print('Original disposition unchanged. No post-hoc clearance. Old raw lines below.',file=o)
    for n in (971,972,981):print('C138',n,lines[138][n-1],file=o)
    ck('old draft static process expression',[143],static_calls(lines[140],'subprocess.Popen'))
    ck('old draft location','def supervisor(z):',lines[140][136])
    ck('active artificial comparator calls original supervisor',[187],static_calls(lines[141],'s.supervise'))
    ck('old artificial substitutions',['c.Origin.read_cell=simulated_take','m._job=simulated_job'],
       [l.strip() for l in lines[141][123:125]])
    ck('original supervisor process call',[143],static_calls(lines[126],'subprocess.run'))
    for n,case,rc in ((40,'accepted',0),(46,'decline',1),(52,'omit_profiled',1)):
        ck('existing synthetic exit '+case,case+f' real worker exit expected {rc} observed {rc} MATCH',lines[151][n-1])
    print('Source expressions and PS command records above are two different scopes. No system-wide process claim.',file=o)

def scan(logs,bodies):
    calls=[item for group in logs for item in group['calls']]
    top=logs[0]
    print(top['scope'],file=o)
    ck('current PS range',list(range(205,234)),[c['n'] for c in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    for c in calls:
        n=c['n']
        label=str(n)+' '+c['note']
        suffix=top['dir']
        pre=top['common'][:c['prefix']-len(suffix)]
        ck(label+' prefix',True,pre.endswith(';') and len(pre+suffix)==c['prefix'])
        cmd=c['cmd']
        ck(label+' exit',0,c['rc'])
        ck(label+' destructive or network',[],[m.group(0) for m in shell.finditer(pre+suffix+cmd)])
        ck(label+' exclusive','body' in c,"'CreateNew'" in cmd)
        ck(label+' remote wrapper or log references',[],re.findall(r'\$i(?:49|5[2345])\b|ssh_log\.py',cmd))
        if 'body' in c:
            name=c['body']
            ck(label+' named body',True,("$f=Join-Path $d '"+name+"'") in cmd and cmd.count('@@BODY@@')==1)
            data=bodies[name].removesuffix('\n')
            cmd=cmd.replace('@@BODY@@',data.replace('\n','\r\n') if c['cr'] else data)
        print('command with masked unused constants',n,digest((pre+suffix+cmd).encode()),file=o)
    ck('current direct Python commands',[(215,'writer_j.py'),(222,'leaf_j.py'),(227,'accept_j.py')],python_calls(calls))
    deny={'remove','unlink','rename','rmdir','rmtree','kill','chmod','system','fork','posix_spawn','Popen','connect','sendto','bind','execv','truncate','run','replace','call'}
    for name,body in bodies.items():
        if not name.endswith('.py'):continue
        nodes=[a.func for a in ast.walk(ast.parse(body)) if isinstance(a,ast.Call)]
        ck('current direct destructive, process or network API '+name,[],
           [ast.unparse(a) for a in nodes if isinstance(a,ast.Attribute) and a.attr in deny
            and isinstance(a.value,ast.Name) and a.value.id in ('os','socket','shutil','subprocess','sys')])
        print('review separately, module loading or file access',name,[ast.unparse(f) for f in nodes
              if ast.unparse(f) in ('exec','compile','open') or isinstance(f,ast.Attribute)
              and f.attr in ('read_bytes','open','write_text','write_bytes','read')],file=o)

def run():
    refs=local('refs_j.json')
    logs=[local('calls_j%d.json'%n) for n in range(1,4)]
    ck('named rows',85,len(refs))
    ck('distinct paths',85,len(set(f for i,label,f,h in refs)))
    hashes={}
    docs={}
    paths={}
    bodies={}
    for i,label,p,h in refs:
        data=checked(T/p,h,'C'+str(i)+' '+label)
        hashes[i]=h
        paths[i]=p
        if i in (12,126,130,131,132,133,134,137,138,140,141,143,144,145,146,149,150,151) or i>=160:
            docs[i]=data.decode('utf-8-sig').splitlines()
        if i>=160:bodies[(T/p).relative_to(D).as_posix()]=data.decode('utf8')
    for name in ('research-core','research-analysis'):
        h=next(t.split()[1] for t in docs[12] if t.startswith(name+' '))
        checked(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07 '+name)
    for i,j,n in ((130,131,24),(132,150,68),(133,134,90)):
        ck('pinned receipt '+str(i),'draft sha256 after fill: '+hashes[i],docs[j][1])
        ck('terminal '+str(j),'RESULT: PASS',docs[j][-1])
        ck('size '+str(j),'claims: %d (deferred to executor: 0)'%n,docs[j][2])
        rows=[l.split(' | ') for l in docs[i] if re.match(r'^C\d+ [|] ',l)]
        ck('declared '+str(i),n,len(rows))
        for k,kind,f,h in rows:
            # Compare the adjacent receipt only. Do not load other cells, data or older logs.
            ack=k+' '+kind+' '+str(T/f[3:])+' expected '+h+' | observed '+h+' | MATCH'
            ck('pair '+str(i)+' '+k,1,docs[j].count(ack))
    orig=[r.split('\t') for r in docs[137][1:]]
    common=[r.split('\t') for r in docs[149][1:] if r.split('\t')[0] in ('Wayformer','both')]
    ck('C4513 common and WF declaration',26,len(common))
    ck('distinct common and WF programs',26,len(set(r[-2] for r in common)))
    ck('owner runtime count',31,len(orig))
    ck('distinct owner paths',31,len(set(r[-2] for r in orig)))
    ck('all C4513 shared and WF references in original runtime',True,
        set(tuple(r[-2:]) for r in common)<=set(tuple(r[-2:]) for r in orig))
    ck('remaining owner bindings',[59,103,104,122,129],
       sorted(int(r[1]) for r in orig if r[-2:] not in [v[-2:] for v in common]))
    for i,record,outer,also in ((161,163,164,[162]),(167,168,169,[]),(170,172,173,[171,165,166])):
        tag='C'+str(i)
        ck(tag+' actual exit',['exit=0'],[line for line in docs[outer] if line.startswith('exit=')])
        for k in [i]+also:ck(tag+' before and after '+str(k),2,docs[outer].count(paths[k]+' '+hashes[k]))
        ck(tag+' outer result',1,docs[outer].count(paths[record]+' '+hashes[record]))
        ck(tag+' last','RESULT: PASS',docs[record][-1])
        print(tag,'record lines',len(docs[record]),'comparison lines',sum(x.endswith(' MATCH') for x in docs[record]),file=o)
    prior(docs)
    scan(logs,bodies)
    print('Scope only above. Excludes PS beyond interval, native libraries, arbitrary indirect effects of code, review tools and any actual site. No site command. See handoff for tail and limits.',file=o)
    print('RESULT: PASS',file=o)
with (R/'audit_j.txt').open('x',encoding='utf8',newline='\n') as o:run()
