"""29K local audit. Distinguish PS chronology, direct Python source calls and test records.
No search outside the explicit names and no invocation of the code under study.
"""
import ast,hashlib,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'
FIXED={"calls_k1.json":"63cd26d4ead9122a995431421b56ab8748cf2838a55201508afe03e23168fcde","calls_k2.json":"78458bca606f165116f9dc548cd2e0678a667daa7780efbfbd8365788a11d397","calls_k3.json":"040d26648465d12771829764b07cd9876d1d2884bd316d77ea510c22111cd8d6","refs_k.json":"4816e679fadec609107ef08ba63072bc44431d28c8857cdd3094173c91e417df"}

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


def scan(logs,bodies):
    calls=[item for group in logs for item in group['calls']]
    top=logs[0]
    print(top['scope'],file=o)
    ck('current PS range',list(range(239,265)),[c['n'] for c in calls])
    shell=re.compile(r'(?i)(?:^|[;\n&|{])\s*((?:remove|clear|set|move|rename|stop|copy|start|invoke|out|add)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|move)\(|(?:^|\s)>>?\s')
    for c in calls:
        n=c['n']
        label=str(n)+' '+c['note']
        suffix=top['dirs'][int(246<=n<=261)]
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
    ck('current direct Python commands',[(244,'audit_j.py'),(248,'anchors_k.py'),(254,'stage_k.py'),(259,'check_k.py'),(263,'cl958_reviewer_tools_v6/r3/commit_gate.py'),(264,'cl834_reviewer_dispatch_conflict_check/handover_digest.py')],python_calls(calls))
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
    refs=local('refs_k.json')
    logs=[local('calls_k%d.json'%n) for n in range(1,4)]
    ck('named rows',76,len(refs))
    ck('unique paths',76,len(set(f for i,label,f,h in refs)))
    hashes={}
    docs={}
    paths={}
    bodies={}
    for i,label,p,h in refs:
        b=checked(T/p,h,'C'+str(i)+' '+label)
        hashes[i]=h
        paths[i]=p
        if i in (12,15,16,108,126,129,137,152,153,178,179,180,181,182) or i>=190:
            docs[i]=b.decode('utf-8-sig').splitlines()
        if i>=190 or i in (180,181):
            bodies[Path(p).name if i==181 else 'records/outer_audit_j.txt' if i==180 else
                   (T/p).relative_to(D).as_posix()]=b.decode('utf8')
    for name in ('research-core','research-analysis'):
        h=next(t.split()[1] for t in docs[12] if t.startswith(name+' '))
        checked(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md',h,'前提 §0 release 07 '+name)
    for i,j,n in ((152,153,24),(181,182,63)):
        ck('pinned receipt '+str(i),'draft sha256 after fill: '+hashes[i],docs[j][1])
        ck('terminal '+str(j),'RESULT: PASS',docs[j][-1])
        ck('count '+str(j),'claims: %d (deferred to executor: 0)'%n,docs[j][2])
        rows=[l.split(' | ') for l in docs[i] if re.match(r'^C\d+ [|] ',l)]
        ck('declared '+str(i),n,len(rows))
        for k,kind,f,h in rows:
            ack=k+' '+kind+' '+str(T/f[3:])+' expected '+h+' | observed '+h+' | MATCH'
            ck('pair '+str(i)+' '+k,1,docs[j].count(ack))
    for i,record,outer,also in ((178,179,180,[]),(191,192,193,[]),(196,197,201,[194,195]),
                                (202,204,205,[203,194,195,198,200,199])):
        tag='C'+str(i)
        ck(tag+' actual exit',['exit=0'],[l for l in docs[outer] if l.startswith('exit=')])
        for k in [i]+also:ck(tag+' before and after '+str(k),2,docs[outer].count(paths[k]+' '+hashes[k]))
        ck(tag+' record',1,docs[outer].count(paths[record]+' '+hashes[record]))
        ck(tag+' terminal','RESULT: PASS',docs[record][-1])
        print(tag,'lines',len(docs[record]),'comparisons',sum(x.endswith(' MATCH') for x in docs[record]),file=o)
    ck('old hold retained',True,any('accept_owner.py' in l and 'HOLD' in l for l in docs[179]))
    ck('one binding delta',[74],[i for i,(a,b) in enumerate(zip(docs[108],docs[198]),1) if a!=b])
    ck('length of meter',len(docs[108]),len(docs[198]))
    def node(lines,name):
        return next(n for n in ast.parse('\n'.join(lines)).body if isinstance(n,ast.FunctionDef) and n.name==name)
    old=node(docs[15],'_cell')
    new=node(docs[194],'_cell')
    # Check the unmodified per-window code, not just its signature.
    def window(q):
        return ast.dump(next(v for v in q.body if isinstance(v,ast.For) and isinstance(v.target,ast.Tuple)))
    ck('per-window algorithm unchanged',True,window(old)==window(new))
    checks=node(docs[16],'configuration').body[2].body[1:]
    ck('all origin checks unchanged',True,[ast.dump(x) for x in checks]==
       [ast.dump(x) for x in node(docs[194],'validate_one').body])
    ck('one call to original controller',[163],static_calls(docs[195],'s.supervise'))
    ck('one original worker',[128],static_calls(docs[195],'s.worker'))
    ck('one original subprocess invocation in supervisor',[143],static_calls(docs[126],'subprocess.run'))
    ck('new reader calls old configuration',[],static_calls(docs[194],'w.configuration'))
    ck('new admin file',[134],static_calls(docs[195],'os.open'))
    ck('journal exclusive+nofollow',True,'os.O_EXCL|os.O_NOFOLLOW' in docs[195][133])
    ck('new code direct write hook exceptions',[],static_calls(docs[195],'sys.addaudithook'))
    prior={int(i):(p,h) for role,i,p,h in (l.split('\t') for l in docs[137][1:])}
    oldpairs={v for k,v in prior.items() if k not in (59,104,108)}
    stage=[r.split('\t') for r in docs[200][1:]]
    ck('all stage rows from fixed sources',True,all((f,h) in set((paths[i],hashes[i]) for i in paths)
       for f,g,h in stage))
    ck('kept exactly the 28 unchanged programs',True,oldpairs=={(f,h) for f,g,h in stage if f==g and
       f not in (paths[194],paths[195],paths[199])} and len(oldpairs)==28)
    ck('materialize one delta',[(paths[198],paths[108])],[(f,g) for f,g,h in stage if f!=g])
    ck('runtime programs from staged rows',True,docs[199][1:]==[g+'\t'+h for f,g,h in stage[:-1]])
    scan(logs,bodies)
    print('The single child, original OS access, private journal and process wait are static program evidence ONLY. PC direct process list excludes review tool internals, indirect or native code and shell calls outside this range. No inspection of live files. See handoff for tail.',file=o)
    print('RESULT: PASS',file=o)
with (R/'audit_k.txt').open('x',encoding='utf8',newline='\n') as o:run()
