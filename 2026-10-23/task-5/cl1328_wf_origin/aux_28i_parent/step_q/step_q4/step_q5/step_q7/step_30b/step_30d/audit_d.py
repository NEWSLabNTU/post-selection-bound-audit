"""30D new administrative scope only. Explicit records and source text, no live probe."""
from hashlib import sha256
from pathlib import Path
import ast, json, re, sys, traceback
from contextlib import redirect_stdout,redirect_stderr

D=Path(__file__).resolve().parent
T=D.parents[7]
R=D/'records'
BASE='5a2d5124ba2bd393bf2808178474474f9f9b64ff1bd2797d497a500998ebbf63'
digest=lambda b: sha256(b).hexdigest()


def eq(label,observed,expected):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected or type(observed)!=type(expected):
        raise ValueError(label)


def main():
    raw=(R/'base_d.tsv').read_bytes()
    eq('manifest',digest(raw),BASE)
    eq('workspace',(T==Path.cwd() and D.relative_to(T).parts[0]=='cl1328_wf_origin'),True)
    docs={}
    pins={}
    paths={}
    for line in raw.decode().splitlines():
        role,n,p,h=line.split('\t')
        i=int(n)
        file=T/p
        b=file.read_bytes()
        eq(role+' C'+n,digest(b),h)
        paths[i]=file
        pins[i]=h
        # No parsing of the in-domain combined comparison tag, credentials, or older receipts' targets.
        if i in (8801,8701,8188,8192,8274,8282,7199,7651,7652,21,8601) or i>=8810:
            docs[i]=b.decode('utf-8-sig')
    eq('manifest distinct IDs',len(paths),45)
    eq('distinct files',len(set(paths.values())),45)
    for n in (8800,8700,8187,8191,8273,8281,7198):
        receipt=docs[n+1].splitlines()
        eq('receipt C'+str(n),(receipt[1],receipt[-1]),('draft sha256 after fill: '+pins[n],'RESULT: PASS'))
    for n in (8811,8812,8813):
        eq('preplanned C'+str(n),paths[n].name+' '+pins[n] in docs[8814],True)
    data=json.loads(docs[8820])
    common=data['common']
    c=data['calls']
    eq('sequence',[row['n'] for row in c],list(range(1,18)))
    # Detect shell operations, not words in the here-string data lines.
    bad=re.compile(r'(?im)(?:^|[;{}|&\n()])\s*(?:remove-item|clear-content|clear-item|set-content|out-file|rm|erase|del|rmdir|rd|ren|rename-item|move-item|mv|copy-item|cp|git|ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-command|start-process|stop-process|taskkill|kill|icacls|set-acl|chmod|sudo|bash|cmd|powershell|pwsh|iex|invoke-expression|get-childitem|dir|ls|tree)\b|(?:^|\s)>>?\s')
    files=[]
    runs=[]
    for row in c:
        cmd=row['cmd']
        idx=row['n']
        code=common[:row['sz']]+cmd
        eq('shell %d %s rc'%(idx,row['note']),row['rc'],0)
        if 'body' in row:
            name=row['body']
            files.append(name)
            eq('literal exclusive here-string %d'%idx,
               ("\n@@BODY@@\n'@" in cmd,cmd.count('@@BODY@@'),"'CreateNew'" in cmd),(True,1,True))
            pos=next(i for i in paths if paths[i]==D/name)
            eq('body pin',row['sha'],pins[pos])
            text=paths[pos].read_text(encoding='utf-8').rstrip('\n')
            eq('no premature here-end',any(l.startswith("'@") for l in text.splitlines()),False)
            original=code.replace('@@BODY@@',text)
        else:
            original=code
        print('command',idx,'sha256-utf8',digest(original.encode()),flush=True)
        eq('delete, ACL change, overwrite, listing, remote, process or redirection %d'%idx,
           [m.group() for m in bad.finditer(code)],[])
        if 'New-Item' in cmd:
            eq('make working folders only',(idx,cmd.count('New-Item -ItemType Directory -Path'),'-Force' in cmd),(6,2,False))
        runs.extend((idx,m) for m in re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',cmd))
    eq('exclusive files',files,[paths[n].relative_to(D).as_posix() for n in (8810,8811,8812,8813,8814,8816,8818,8819)])
    eq('foreground entry order',runs,[(12,'example_d.py'),(14,'observe_d.py')])
    eq('no other python shell invocation',sum(row['cmd'].lower().count('python ') for row in c),2)
    for out,checks in ((8816,(8812,8811,8813,8814,8810)),(8818,(8813,8811,8814,8812,8815))):
        lines=docs[out].splitlines()
        eq('exit C'+str(out),lines[5],'exit=0')
        for j,n in enumerate(checks):
            exp=paths[n].relative_to(T).as_posix()+' '+pins[n]
            eq('pre post C'+str(n),(lines[j],lines[j+6]),(exp,exp))
        eq('recorded output pin',lines[11],paths[out-1].relative_to(T).as_posix()+' '+pins[out-1])
    eq('example return',docs[8815].splitlines()[-1],'PASS SYNTHETIC BOUNDARY ONLY')
    eq('foreground return',docs[8817].splitlines()[-1],'PASS EMPTY INTERVAL ONLY / HOLD_PARENT / NO REQUEST OR LIVE RECEIPT')
    eq('same record',docs[8818].splitlines()[12:],docs[8817].splitlines())
    eq('epoch count',docs[8817].count('pending expected (6, 6, 0) observed (6, 6, 0)'),7)
    eq('private identities not in handback',any('joint-administrative-observation' in docs[i] for i in (8817,8818,8819)),False)
    eq('per-level changes',sum(l.startswith('slot ') for l in docs[8815].splitlines()),48)
    blocked=set('remove unlink rmdir rmtree rename replace move copyfile chmod chown makedirs mkdir listdir scandir iterdir glob rglob walk send sendall connect socket execv system run Popen startfile kill write_bytes write_text read fresh own SetFileInformationByHandle DeleteFileW RemoveDirectoryW NtSetInformationFile MoveFileExW'.split())
    def calls(node):
        return [(z.lineno,ast.unparse(z.func),z) for z in ast.walk(node) if isinstance(z,ast.Call)]
    trees={n:ast.parse(docs[n]) for n in (8811,8812,8813,7651,21)}
    for n in (8811,8812,8813):
        ca=calls(trees[n])
        eq('new source C%d destructive, transport, enumeration, new objects or process calls'%n,
           [(k,f) for k,f,node in ca if f.rsplit('.',1)[-1] in blocked],[])
        print('C%d explicit file, binding and execution sites'%n,sorted((k,f) for k,f,node in ca
              if f in ('compile','exec','nt.open_root','nt.create','nt.my_user','nt.api','loan._loan','cu.bind','query') or
              f.endswith(('.read_bytes','.open'))),flush=True)
        eq('exclusive record C'+str(n),[ast.literal_eval(x.args[0]) for _,fn,x in ca if fn.endswith('.open')],
           ['x'] if n in (8812,8813) else [])
        if n!=8811:
            eq('no receiver or loader C'+str(n),[f for k,f,node in ca if 'receive' in f or '_linked' in f],[])
    tree=trees[8811]
    const={z.targets[0].id:ast.literal_eval(z.value) for z in tree.body
           if isinstance(z,ast.Assign) and isinstance(z.targets[0],ast.Name) and z.targets[0].id in
           ('_PRIOR','_ANCHOR','_CODES','_SHARE_DELETE','_SHARE_RW','_ACCESS','_OPTIONS','_OPEN')}
    eq('prior receipts and source constants',(const['_PRIOR'],const['_ANCHOR']),(pins[8760],pins[8754]))
    lock=tuple(line.split('\t')[-1] for line in docs[7652].splitlines()[1:])
    eq('original source order',lock,tuple(pins[i] for i in (36,24,21,22,23,20,7502,7651)))
    eq('application exact',const['_CODES'],lock)
    eq('masks',tuple(const[k] for k in ('_SHARE_DELETE','_SHARE_RW','_ACCESS','_OPTIONS','_OPEN')),
       (4,3,0x1200a0,0x200021,1))
    ntcalls={f:node for _,f,node in calls(tree) if f in ('nt.create','nt.open_root')}
    eq('drive arguments',[ast.unparse(v) for v in ntcalls['nt.open_root'].args],['part','access','share','None','disp','opts','None'])
    eq('relative arguments',[ast.unparse(v) for v in ntcalls['nt.create'].args][4:],
       ['None','0','share','disp','opts','None','0'])
    def function(tree,name):
        return next(z for z in tree.body if isinstance(z,ast.FunctionDef) and z.name==name)
    original=function(trees[7651],'receive')
    new=function(tree,'receive')
    signature=[v.arg for v in original.args.kwonlyargs]
    eq('original arguments',[v.arg for v in new.args.kwonlyargs],signature)
    eq('all arguments',len(signature),8)
    at=[z for z in ast.walk(new) if isinstance(z,ast.With) and
        ast.unparse(z.items[0].context_expr)=='session.holding()']
    eq('one retained section',len(at),1)
    calls_in=[z for k,f,z in calls(at[0]) if f=="q['receive']"]
    eq('one inner call and only inside', (len(calls_in),sum(f=="q['receive']" for _,f,z in calls(tree))),(1,1))
    eq('no input swap',[(v.arg,ast.unparse(v.value)) for v in calls_in[0].keywords],[(n,n) for n in signature])
    eq('completion before return',next(z for z in new.body if isinstance(z,ast.Try)).body[-1].lineno>at[0].end_lineno,True)
    port={v[0]:v[1] for v in (line.split('\t') for line in docs[8819].splitlines()[1:])}
    historical=next(line.split('\t')[2] for line in docs[8601].splitlines() if line.startswith('actual_argv\t'))
    eq('original command retained',port['actual_argv'],historical)
    send=function(trees[21],'send_once')
    command=next(z.value for z in ast.walk(send) if isinstance(z,ast.Assign) and ast.unparse(z.targets[0])=='cmd')
    eq('original command syntax',ast.dump(command)==ast.dump(ast.parse(historical,mode='eval').body),True)
    print('Covered Codex PowerShell calls 1-17 and three new Python sources. Prior command reviewed as text only.')
    print('No machine tracing. No other processes, namespace searches, live access, root operations or DLL audit.')
    print('Packaging, this scanner and publication are recorded separately in the handoff.')
    print('PASS LOCAL EVIDENCE AND STATIC ENTRY ONLY')


if __name__=='__main__':
    with (R/'audit_d.txt').open('x',encoding='utf8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
