"""30E new administrative scope only. Explicit records and source text, no live probe."""
from hashlib import sha256
from pathlib import Path
import ast, json, re, sys, traceback
from contextlib import redirect_stdout,redirect_stderr

D=Path(__file__).resolve().parent
T=D.parents[8]
R=D/'records'
BASE='d0e5015fab286a303789e3adfae9db88e6a9e5a4a9a9e6553df35ac4b392dad9'
digest=lambda b: sha256(b).hexdigest()


def eq(label,observed,expected):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected or type(observed)!=type(expected):
        raise ValueError(label)


def main():
    raw=(R/'base_host.tsv').read_bytes()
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
        eq(role+' C'+n,digest(b)==h,True)
        paths[i]=file
        pins[i]=h
        # No parsing of the in-domain combined comparison tag, credentials, or older receipts' targets.
        if i in (8801,8827,8192,7199) or i>=8870:
            docs[i]=b.decode('utf-8-sig')
    eq('manifest distinct IDs',len(paths),55)
    eq('distinct files',len(set(paths.values())),55)
    for n in (8826,8800,8191,7198):
        receipt=docs[n+1].splitlines()
        eq('receipt C'+str(n),(receipt[1],receipt[-1]),('draft sha256 after fill: '+pins[n],'RESULT: PASS'))
    for n in (8872,8873,8874):
        eq('plan C'+str(n),paths[n].name+' '+pins[n] in docs[8875],True)
    data=json.loads(docs[8881])
    common=data['common']
    c=data['calls']
    eq('sequence',[row['n'] for row in c],list(range(1,22)))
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
            eq('make working folders only',(idx,cmd.count('New-Item -ItemType Directory -Path'),'-Force' in cmd),(7,2,False))
        runs.extend((idx,m) for m in re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',cmd))
    eq('exclusive files',files,[paths[n].relative_to(D).as_posix() for n in (8870,8871,8872,8873,8874,8875,8877,8878,8880)])
    eq('foreground Python only',runs,[(17,'check_host.py')])
    eq('Python shell references',sum(row['cmd'].lower().count('python ') for row in c),1)
    eq('PowerShell scripts',[(row['n'],m) for row in c for m in re.findall(r'& "\$d/([^"]+)"',row['cmd'])],[(20,'parse_host.ps1')])
    for out,checks in ((8877,(8874,8872,8873,8875,8871)),(8880,(8878,8873,8875))):
        lines=docs[out].splitlines()
        k=len(checks)
        eq('exit C'+str(out),lines[k],'exit=0')
        for j,n in enumerate(checks):
            exp=paths[n].relative_to(T).as_posix()+' '+pins[n]
            eq('pre post C'+str(n),(lines[j],lines[j+k+1]),(exp,exp))
        eq('recorded output pin',lines[2*k+1],paths[out-1].relative_to(T).as_posix()+' '+pins[out-1])
        eq('retained suffix',docs[out-1].splitlines()[-len(lines[2*k+2:]):]==lines[2*k+2:],True)
    eq('local isolated test',docs[8876].splitlines()[-1],'PASS NEW JOIN ONLY / NO EXECUTION OF BOUND ENTRY OR TRANSPORT')
    eq('syntax',docs[8879].splitlines()[-1],'PASS SYNTAX ONLY')
    for n in (8873,8878):
        eq('PowerShell write/transport/risky C'+str(n),[m.group() for m in bad.finditer(docs[n])],[])
    eq('exclusive parser log',"'CreateNew'" in docs[8878],True)
    eq('one reserved process invocation text, not executed',docs[8873].count('| & $exe -IB -X utf8 -c $boot'),1)
    eq('no command substitution in bootstrap','$' in docs[8873].split('$boot=@"\n')[1].split('\n"@')[0],False)
    blocked=set('remove unlink rmdir rmtree rename replace move copyfile chmod chown makedirs mkdir listdir scandir iterdir glob rglob walk send sendall connect socket execv system run Popen startfile kill write_bytes write_text read fresh own SetFileInformationByHandle DeleteFileW RemoveDirectoryW NtSetInformationFile MoveFileExW'.split())
    def calls(node):
        return [(z.lineno,ast.unparse(z.func),z) for z in ast.walk(node) if isinstance(z,ast.Call)]
    for n in (8872,8874):
        tree=ast.parse(docs[n])
        ca=calls(tree)
        eq('new code C%d destructive or enumerating API'%n,[(k,f) for k,f,node in ca if f.rsplit('.',1)[-1] in blocked and f!='ast.walk'],[])
        print('C%d explicit file, binding and execution sites'%n,sorted((k,f) for k,f,node in ca
              if f in ('compile','exec','nt.open_root','nt.create','nt.my_user','nt.api','cu.bind','caller.receive') or
              f.endswith(('.read_bytes','.open','.read_text'))),flush=True)
        eq('exclusive record C'+str(n),[ast.literal_eval(x.args[0]) for _,fn,x in ca if fn.endswith('.open')],
           ['x'] if n==8874 else [])
        if n==8874:
            eq('new test cannot call real entry',[(k,f) for k,f,node in ca if f in ('_original','runtime','assemble','caller.receive','observe_original','part')],[])
        else:
            p=next(ast.literal_eval(z.value) for z in tree.body if isinstance(z,ast.Assign) and ast.unparse(z.targets[0])=='PIN')
            eq('host matches administrative references',all(paths[n]==T/name and pins[n]==h for n,(name,h) in p.items() if n in pins),True)
            eq('two original 30B bindings left for actual receiver',sorted(set(p)-set(pins)),[8273,8760])
    print('Covered Codex PowerShell calls 1-21. No run of original entry, nested process, previously tested programs or request.')
    print('No machine tracing, DLL audit, paths beyond explicit inputs or live-state claims. Packaging and audit calls covered manually.')
    print('PASS LOCAL HOST RECORDS ONLY')


if __name__=='__main__':
    with (R/'audit_host.txt').open('x',encoding='utf8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
