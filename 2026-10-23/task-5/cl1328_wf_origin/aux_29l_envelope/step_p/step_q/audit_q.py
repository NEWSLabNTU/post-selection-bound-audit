"""Scope: 29Q Codex exec submissions 1..31, identified task inputs and four new program files."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout, redirect_stderr
import re, ast, json, traceback, sys
D = Path(__file__).resolve().parent
T = D.parents[3]
A = T/'cl1328_wf_origin/aux_28i_parent/step_q'
R = D/'records'


def ck(name, seen, wanted):
    print(name,'observed',seen,'expected',wanted,flush=True)
    if seen!=wanted:
        raise ValueError(name)


def scan():
    raw=(R/'base_q.tsv').read_bytes()
    ck('version of task inventory',sha256(raw).hexdigest(),'5b9c47dc31aac0d7b6fe3424f8994b0145a5ee5ee494bd2daa03a9f3bcf2e6a0')
    refs={}
    for line in raw.decode('utf-8').splitlines():
        role,k,file,h=line.split('\t')
        b=(T/file).read_bytes()
        ck(role+' '+k+' '+file,sha256(b).hexdigest(),h)
        refs[int(k)]=(file,h)
    ck('previous inputs, skills, current files',len(refs),60+2+19)
    for i,j in [(7400,7401),(7181,7182),(7007,7032),(7023,7041),(7059,7063),
                (7198,7199),(7402,7403),(7411,7412),(7,8),(3111,3112)]:
        lines=(T/refs[j][0]).read_text(encoding='utf-8-sig').splitlines()
        ck('receipt '+str(j),(lines[1],lines[-1]),('draft sha256 after fill: '+refs[i][1],'RESULT: PASS'))
    for tab,seq in [(7510,(1630,1641,1714,1937,1939,2441,3988,5123,5251,5411,7410,7509)),
                    (7511,(36,24,21,22,23,20,7502))]:
        lines=(T/refs[tab][0]).read_text(encoding='utf-8').splitlines()
        ck('table '+str(tab),lines[1:]==['C%d\t%s\t%s'%(i,*refs[i]) for i in seq],True)
    scripts=[]
    slots=[]
    for i in (1,2,3):
        record=json.loads((R/('calls%d.json'%i)).read_bytes())
        for call in record['calls']:
            text=call['cmd']
            n=call['n']
            if 'body' in call:
                name=call['body']
                f=A/name[2:] if name.startswith('a/') else D/name
                payload=f.read_bytes()
                ck('PS new '+str(n),sha256(payload).hexdigest(),call['sha'])
                ck('bounded literal '+str(n),text.count('@@BODY@@')==1 and
                   "'CreateNew'" in text and not re.search(br"(?m)^'@",payload),True)
                text=text.replace('@@BODY@@',payload.decode('utf-8').rstrip('\n'))
                text=text[:text.index("$buf=@'")]+'$buf=CONTENT'+text[text.rindex("'@; $bytes=")+2:]
            slots.append((n,call['rc']))
            print('PS',n,call['note'],'rc',call['rc'])
            scripts.append(record['common'][:call['prefix']]+text)
    ck('PS ordered receipts',slots,[(i,0) for i in range(1,32)])
    ck('only local Python checks',[i for i,s in enumerate(scripts,1)
                                  if re.search(r'(?i)(?:^|;)\s*python\b',s)],[17,30])
    for n,bind in [(17,(7502,7503,7504)),(30,(7509,7510,7512,7513))]:
        before,after=scripts[n-1].split('python -IB')
        ck('pre and post bound '+str(n),all(refs[i][1] in before and refs[i][1] in after
                                          for i in bind),True)
    bad_cmd=re.compile(r'(?im)(?:^|[;{}|\n&])\s*(?:remove-item|clear-content|set-content|rm|erase|del|rmdir|rd|ren|move-item|mv|copy-item|cp|git|ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-command|start-process|stop-process|taskkill|kill|icacls|set-acl|chmod|sudo|bash|cmd|powershell|pwsh|iex|invoke-expression)\b|(?:^|\s)>>?\s')
    ck('PS destructive or transport',[(i,m.group()) for i,p in enumerate(scripts,1)
                                      for m in bad_cmd.finditer(p)],[])
    deny={'unlink','rmdir','remove','rmtree','system','kill','Popen','popen','rename',
          'replace_file','connect','socket','urlopen','write_text','write_bytes','chmod','chown',
          'startfile','execv','spawn','send','sendall','request'}
    bad=[]
    special=[]
    for f in (D/'check_q24.py',D/'join_wf_q.py',A/'check_q23.py',A/'loader_q.py'):
        tree=ast.parse(f.read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if not isinstance(node,ast.Call):
                continue
            op=getattr(node.func,'attr',getattr(node.func,'id',''))
            if op in deny or op=='run' and isinstance(node.func,ast.Attribute):
                bad.append((f.name,node.lineno,op))
            if op=='open':
                print('exclusive check record',f.name,node.lineno)
                if not f.name.startswith('check_q') or not node.args or getattr(node.args[0],'value',None)!='x':
                    bad.append((f.name,node.lineno,op))
            if op=='exec':
                special.append((f.name,ast.unparse(node.args[0].args[0])))
                print('measured source load',f.name,node.lineno)
    ck('new Python prohibited calls',bad,[])
    ck('definition loads',sorted(special),[('check_q23.py','src'),('loader_q.py','programs[0]')])
    print('Scope: PC current exec submissions 1-31 excluding inert literals, new source AST only. Does not observe transitive code, runtime, host, tool internals, or audit and handoff tail. No SSH log consulted.')
    print('PASS 29Q LOCAL INVENTORY AND SCAN')


if __name__=='__main__':
    with (R/'audit_q.txt').open('x',encoding='utf-8',newline='\n') as s:
        with redirect_stdout(s), redirect_stderr(s):
            try:
                scan()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
