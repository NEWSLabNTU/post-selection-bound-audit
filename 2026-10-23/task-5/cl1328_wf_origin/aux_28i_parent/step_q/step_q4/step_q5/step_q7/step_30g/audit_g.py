"""30G new administrative scope only. Explicit records and source text, no live probe."""
from hashlib import sha256
from pathlib import Path
import ast, json, re, sys, traceback
from contextlib import redirect_stdout,redirect_stderr

D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
BASE='fc5b23b1f66b035440f59967348a3c9cf4b58bd7d357c90388eda87d5ec9bbbc'
digest=lambda b: sha256(b).hexdigest()


def eq(label,observed,expected):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected or type(observed)!=type(expected):
        raise ValueError(label)


def main():
    raw=(R/'base_g.tsv').read_bytes()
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
        if i in (9001,8282,8188,8284,8278,8414,7823,8447,8449,7699) or i>=9200:
            docs[i]=b.decode('utf-8-sig')
    eq('manifest distinct IDs',len(paths),64)
    eq('distinct files',len(set(paths.values())),64)
    for n in (9000,8281,8187,8283,8277,8413,7822,8446,8448,7698):
        receipt=docs[n+1].splitlines()
        eq('receipt C'+str(n),(receipt[1],receipt[-1]),('draft sha256 after fill: '+pins[n],'RESULT: PASS'))
    for n in (9201,9202,9203,9204):
        eq('preplanned C'+str(n),paths[n].name+' '+pins[n] in docs[9205],True)
    data=json.loads(docs[9208])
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
            eq('make working folders only',(idx,cmd.count('New-Item -ItemType Directory -Path'),'-Force' in cmd),(8,2,False))
        runs.extend((idx,m) for m in re.findall(r'python -IB -X utf8 "\$d/([^"]+)"',cmd))
    eq('exclusive files',files,[paths[n].relative_to(D).as_posix() for n in (9200,9201,9202,9203,9204,9205,9207)])
    eq('foreground entry order',runs,[(16,'check_g.py')])
    eq('no other python shell invocation',sum(row['cmd'].lower().count('python ') for row in c),1)
    for out,checks in ((9207,(9204,9201,9202,9203,9205)),):
        lines=docs[out].splitlines()
        eq('exit C'+str(out),lines[5],'exit=0')
        for j,n in enumerate(checks):
            exp=paths[n].relative_to(T).as_posix()+' '+pins[n]
            eq('pre post C'+str(n),(lines[j],lines[j+6]),(exp,exp))
        eq('recorded output pin',lines[11],paths[out-1].relative_to(T).as_posix()+' '+pins[out-1])
    eq('hand case status',docs[9206].splitlines()[-1],'PASS NEW ARGUMENT ROUTING ONLY / NO STORED VALUES OR OLD PROCEDURE')
    eq('same output tail',docs[9207].splitlines()[12:]==docs[9206].splitlines()[-25:],True)
    eq('no A23 reopening in new commands',[x['n'] for x in c if any(s in x['cmd'] for s in
        ('invoke30.ps1','host30.py','observe30b_r2.txt','ssh_log.py','a23_30e_'))],[])
    blocked=set('remove unlink rmdir rmtree rename replace move copyfile chmod chown makedirs mkdir listdir scandir iterdir glob rglob walk send sendall connect socket execv system run Popen startfile kill write_bytes write_text read fresh own SetFileInformationByHandle DeleteFileW RemoveDirectoryW NtSetInformationFile MoveFileExW'.split())
    def calls(node):
        return [(z.lineno,ast.unparse(z.func),z) for z in ast.walk(node) if isinstance(z,ast.Call)]
    for n in (9201,9202,9204):
        tree=ast.parse(docs[n])
        seen=calls(tree)
        eq('no destructive, process, network or listing calls C%d'%n,
           [(k,f) for k,f,node in seen if f.rsplit('.',1)[-1] in blocked and f!='ast.walk'],[])
        eq('exclusive record C'+str(n),[ast.literal_eval(x.args[0]) for _,fn,x in seen if fn.endswith('.open')],
           ['x'] if n==9204 else [])
        extract=[(k,f) for k,f,node in seen if f in ('compile','exec') or f.endswith(('.read_text','.read_bytes','.open'))]
        print('C%d read, write, dynamic sites'%n,sorted(extract),flush=True)
        if n in (9201,9202):
            eq('no direct I/O or exec C'+str(n),extract,[])
            expected=['p.returned','r.read_inputs'] if n==9201 else ['port.wayformer']
            eq('one endpoint each C'+str(n),sorted(f for k,f,node in seen if f in expected),expected)
    print('Scope is this local 30G assignment, 17 Codex PowerShell calls and the three new Python files.')
    print('Excludes OS internals, other sessions and prior activity. No old campaign or private result inspection.')
    print('The audit call, package and gate are documented separately.')
    print('PASS NEW LOCAL SCOPE ONLY')


if __name__=='__main__':
    with (R/'audit_g.txt').open('x',encoding='utf8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
