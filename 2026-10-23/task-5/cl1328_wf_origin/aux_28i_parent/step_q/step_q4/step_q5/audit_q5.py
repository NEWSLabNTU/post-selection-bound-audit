"""29Q5 A24 endpoint. PC command log supplied by this thread only, PS1..20."""
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
from hashlib import sha256
import ast,json,re,sys,traceback
D=Path(__file__).resolve().parent
T=D.parents[4]
R=D/'records'


def check(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise ValueError(name)


def scan():
    raw=(R/'base_q5.tsv').read_bytes()
    check('input inventory',sha256(raw).hexdigest(),'22a05de1164bd84453b0673f630b978412b6bd5c7a99b3c6bad57591e1869b48')
    sources={}
    for line in raw.decode('utf-8').splitlines():
        role,key,path,pin=line.split('\t')
        b=(T/path).read_bytes()
        check(role+' C'+key+' '+path,sha256(b).hexdigest(),pin)
        sources[int(key)]=(path,pin)
    check('originals, skills, new before audit',len(sources),47+2+9)
    for a,b in ((7700,7701),(7198,7199),(7664,7665),(7181,7182),(7698,7699),(7578,7579),(7402,7403)):
        receipt=(T/sources[b][0]).read_text(encoding='utf-8-sig').splitlines()
        check('receipt '+str(b),(receipt[1],receipt[-1]),
              ('draft sha256 after fill: '+sources[a][1],'RESULT: PASS'))
    calls=json.loads((R/'calls1.json').read_bytes())
    second=json.loads((R/'calls2.json').read_bytes())
    check('same command prefix',calls['common']==second['common'],True)
    calls['calls'].extend(second['calls'])
    old_lock=(T/sources[7510][0]).read_bytes().decode('utf-8').splitlines()
    new_lock=(T/sources[7752][0]).read_bytes().decode('utf-8').splitlines()
    check('addition only',new_lock[:-1]==old_lock,True)
    check('appended source',new_lock[-1].split('\t'),['C7751',*sources[7751]])
    check('checked local receipt','exit=0' in (R/'outer_check_cells_q5.txt').read_text(encoding='utf-8').splitlines(),True)
    scripts=[]
    actual=[]
    for call in calls['calls']:
        body=call['cmd']
        n=call['n']
        if 'body' in call:
            data=(D/call['body']).read_bytes()
            check('new text '+str(n),sha256(data).hexdigest(),call['sha'])
            check('inert literal '+str(n),body.count('@@BODY@@')==1 and
                  "'CreateNew'" in body and not re.search(br"(?m)^'@",data),True)
            body=body.replace('@@BODY@@',data.decode('utf-8').rstrip('\n'))
            body=body[:body.index("$buf=@'")]+'$buf=CONTENT'+body[body.rindex("'@; $bytes=")+2:]
        print('PS',n,call['note'],'rc',call['rc'])
        scripts.append(calls['common'][:call['prefix']]+body)
        actual.append((n,call['rc']))
    check('submitted commands',actual,[(i,0) for i in range(1,21)])
    check('local python',[n for n,p in enumerate(scripts,1) if re.search(r'(?i)(?:^|;)\s*python\b',p)],[18])
    before,after=scripts[17].split('python -IB')
    check('pre/post pinned',all(sources[i][1] in before and sources[i][1] in after
                                for i in (7750,7751,7752,7753,7754)),True)
    bad_cmd=re.compile(r'(?im)(?:^|[;{}|\n&])\s*(?:remove-item|clear-content|set-content|rm|erase|del|rmdir|rd|ren|move-item|mv|copy-item|cp|git|ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-command|start-process|stop-process|taskkill|kill|icacls|set-acl|chmod|sudo|bash|cmd|powershell|pwsh|iex|invoke-expression)\b|(?:^|\s)>>?\s')
    check('PS destructive or transport',[(i,m.group()) for i,p in enumerate(scripts,1)
                                          for m in bad_cmd.finditer(p)],[])
    bad=[]
    imports=[]
    deny={'unlink','rmdir','remove','rmtree','system','kill','Popen','popen','rename','run','replace_file',
          'connect','socket','urlopen','write_text','write_bytes','chmod','chown','startfile','execv',
          'spawn','send','sendall','request','get_sd','my_user','open_token','supervise','send_once'}
    for f in (D/'check_cells_q5.py',D/'wf_cells_q5.py'):
        for node in ast.walk(ast.parse(f.read_bytes())):
            if not isinstance(node,ast.Call):
                continue
            op=getattr(node.func,'attr',getattr(node.func,'id',''))
            if op in deny:
                bad.append((f.name,node.lineno,op))
            if op in ('open_root','mkdir','open','duplicate','close','exec','eval','read_bytes','read_text','import_module'):
                print('reviewed operation',f.name,node.lineno,op)
                if (f.name!='check_cells_q5.py' or op not in ('open','read_bytes','import_module')
                    or (op=='open' and getattr(node.args[0],'value',None)!='x')):
                    bad.append((f.name,node.lineno,op))
            if op=='import_module':
                imports.append((f.name,ast.unparse(node.args[0])))
    check('new code prohibited calls',bad,[])
    check('dynamic import sites',imports,[('check_cells_q5.py','src.stem')])
    print('PC only. Import lock and new callback checked. No A23 active code. No production process, field or resource opened.')
    print('Limits: executable PS text excluding inert literals, new AST only. Excludes audit tail, system internals and transitive definitions. No server or log access.')
    print('PASS 29Q5 LOCAL AUDIT')


if __name__=='__main__':
    with (R/'audit_q5.txt').open('x',encoding='utf-8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try: scan()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
