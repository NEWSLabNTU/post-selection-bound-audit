"""30B. Read the named administrative records only. No namespace searches or live probes."""
from hashlib import sha256
from pathlib import Path
import ast, json, re, sys, traceback
from contextlib import redirect_stdout,redirect_stderr

D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
BASE='7b5e626388f59b75f5f40af55eb2ffe8ea542394892073d1653c7d4c85f662de'
digest=lambda b: sha256(b).hexdigest()


def eq(label,observed,expected):
    print(label,'expected',expected,'observed',observed,flush=True)
    if observed!=expected or type(observed)!=type(expected):
        raise ValueError(label)


def main():
    raw=(R/'base30.tsv').read_bytes()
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
        if i in (8701,8188,8190,8192,8759,8761,8762,8757,8758) or file.suffix=='.py' and i>=8750:
            docs[i]=b.decode('utf-8-sig')
    eq('manifest distinct IDs',len(paths),39)
    eq('distinct files',len(set(paths.values())),39)
    for n in (8700,8187,8189,8191):
        receipt=docs[n+1].splitlines()
        eq('receipt C'+str(n),(receipt[1],receipt[-1]),('draft sha256 after fill: '+pins[n],'RESULT: PASS'))
    for n in (8754,8755,8756):
        eq('preplanned C'+str(n),paths[n].name+' '+pins[n] in docs[8757],True)
    data=json.loads(docs[8762])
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
    eq('exclusive files',files,[paths[n].relative_to(D).as_posix() for n in (8750,8751,8752,8753,8754,8755,8756,8757,8759,8761)])
    eq('foreground entry order',runs,[(17,'hand30b.py'),(19,'observe30b_r2.py')])
    eq('no other python shell invocation',sum(row['cmd'].lower().count('python ') for row in c),2)
    for out,checks in ((8759,(8756,8754,8755,8757,8750)),(8761,(8755,8754,8757,8756,8758))):
        lines=docs[out].splitlines()
        eq('exit C'+str(out),lines[5],'exit=0')
        for j,n in enumerate(checks):
            exp=paths[n].relative_to(T).as_posix()+' '+pins[n]
            eq('pre post C'+str(n),(lines[j],lines[j+6]),(exp,exp))
        eq('recorded output pin',lines[11],paths[out-1].relative_to(T).as_posix()+' '+pins[out-1])
    eq('hand result',docs[8758].splitlines()[-1],'PASS SYNTHETIC ONLY. NO REAL OS OBJECTS OR BUSINESS CALLS.')
    real=docs[8761].splitlines()
    eq('no private tag in administrative view',any('joint-administrative-observation' in l for l in real),False)
    eq('birth record',('first creation new disposition expected 2 observed 2' in real,
                         'unique-protected-directory-at-birth expected True observed True' in real),(True,True))
    eq('backcheck',('metadata-rebind-no-list expected True observed True' in real,
                    'parents-after expected True observed True' in real),(True,True))
    eq('result',real[-2:],['scope-result observed NEW_EMPTY_ONLY NO_AUTHORITY NO_OPEN_LOAN',
                            'ADMIN_COMPLETE_LOCAL_EMPTY_ONLY'])
    print('independent observation category',next(l for l in real if l.startswith('path-class observed ')),flush=True)
    deny=set('remove unlink rmdir rmtree rename replace move copyfile chmod chown makedirs mkdir listdir scandir iterdir glob rglob walk send sendall connect socket execv system run Popen startfile kill write_bytes write_text read flush_file receive register update_acl'.split())
    for n in (8751,8752,8754,8755,8756):
        a=ast.parse(docs[n])
        calls=[(node.lineno,ast.unparse(node.func),node) for node in ast.walk(a) if isinstance(node,ast.Call)]
        eq('C%d static destructive, listing, transport, or business calls'%n,
           [(ln,fn) for ln,fn,_ in calls if fn.rsplit('.',1)[-1] in deny],[])
        print('C%d source and handle review lines'%n,sorted((ln,fn) for ln,fn,_ in calls
              if fn in ('compile','exec','nt.open_root','nt.create','nt.my_user','nt.get_sd','cu.fresh','cu.metadata',
                        'loan._loan','cu.bind','module') or fn.endswith(('.read_bytes','.open'))),flush=True)
        eq('log open modes C'+str(n),[ast.literal_eval(x.args[0]) for _,fn,x in calls if fn.endswith('.open')],
           ['x'] if n in (8752,8755,8756) else [])
        if n==8754:
            eq('original API single sites',tuple(sum(fn==name for ln,fn,_ in calls) for name in
               ('cu.fresh','cu.metadata','loan._loan','nt.create','nt.open_root')),(1,1,1,1,1))
            eq('component disposition open only',[ast.literal_eval(x.args[7]) for _,fn,x in calls if fn=='nt.create'],[1])
            eq('original modules and order',tuple(ast.literal_eval(x.value) for x in a.body
               if isinstance(x,ast.Assign) and x.targets[0].id=='FIXED'),
               (tuple((paths[k].relative_to(T).as_posix(),pins[k]) for k in (20,23,7651,8700,8701)),))
    print('Covered foreground PowerShell 1-21 and five new source texts. Bodies bound, not executed by scanner.')
    print('Not OS tracing. No introspection of DLLs, child processes or live handles. No path or ACL validation by this audit.')
    print('Coverage ends before packaging, audit and publication. Those later tools are manually listed in handoff.')
    print('PASS LOCAL EVIDENCE AUDIT ONLY')


if __name__=='__main__':
    with (R/'audit30.txt').open('x',encoding='utf-8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
