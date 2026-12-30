"""29Q7 Wayformer WOMD. PC command log supplied by this thread only, PS1..33."""
from pathlib import Path
from contextlib import redirect_stdout,redirect_stderr
from hashlib import sha256
import ast,json,re,sys,traceback
D=Path(__file__).resolve().parent.parent
T=D.parents[5]
R=D/'records'


def check(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise ValueError(name)


def scan():
    raw=(R/'base_q7.tsv').read_bytes()
    check('input inventory',sha256(raw).hexdigest(),'93239fec1170f813dfecc227aad74e839f830bebe6f2982f53598ff1a0381042')
    sources={}
    for line in raw.decode('utf-8').splitlines():
        role,key,path,pin=line.split('\t')
        b=(T/path).read_bytes()
        check(role+' C'+key+' '+path,sha256(b).hexdigest(),pin)
        sources[int(key)]=(path,pin)
    check('originals, skills, new before audit',len(sources),81+2+15)
    for a,b in ((7800,7801),(7706,7707),(7822,7823),(7824,7825),(7931,7932),(7206,7207),(3111,3112),(7198,7199),(7698,7699),(8114,8115),(7,8),(8203,8204),(7196,7197),(7411,7412),(7181,7182),(7102,7103),(7104,5412)):
        receipt=(T/sources[b][0]).read_text(encoding='utf-8-sig').splitlines()
        check('receipt '+str(b),(receipt[1],receipt[-1]),
              ('draft sha256 after fill: '+sources[a][1],'RESULT: PASS'))
    def txt(i):
        return (T/sources[i][0]).read_text(encoding='utf-8-sig')
    def constants(i):
        return {a.targets[0].id:a.value.value for a in ast.parse(txt(i)).body
                if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name)
                and isinstance(a.value,ast.Constant)}
    api,direct,prior=map(constants,(21,24,8424))
    for name,i in dict(WRITER=8416,READER=8422,NT=20,PURPOSE=3081).items():
        check('supervisor '+name, api[name]==sources[i][1], True)
    for name,i in dict(ORDER=3113,DIRECTIVE=7411,SUPPORT=23,SUPERVISOR=21,PARENT=22).items():
        check('direct '+name, direct[name]==sources[i][1], True)
    check('original role and run', (api['OP'],api['CHAIN']) == (prior['OP'],prior['RUN']), True)
    check('same dedicated namespace',api['NS']=='WF241_EXISTING_AM28_C',True)
    for tag,src in [('C1925','ORIGINAL'),('C3213','REQ')]:
        refs=[r.split(' | ') for r in txt(3113).splitlines() if r.startswith(tag+' | ')]
        check('one order reference '+tag,len(refs),1)
        check('same approved byte reference '+tag,len(refs[0])==4 and
              refs[0][1]=='exec' and refs[0][3]==api[src],True)
    lock=[[r[0],r[1].replace('\\','/'),r[2]] for r in
          (x.split('\t') for x in txt(7652).splitlines()[1:])]
    check('original host and payload order',lock==[['C'+str(i),*sources[i]] for i in
          (36,24,21,22,23,20,7502,7651)],True)
    host=[ast.literal_eval(a.value) for a in ast.parse(txt(7651)).body if isinstance(a,ast.Assign)
          and isinstance(a.targets[0],ast.Name) and a.targets[0].id=='_SOURCES']
    check('host fixed import digest order',host==[tuple(row[2] for row in lock[:-1])],True)
    argv=[x.split('\t')[2] for x in txt(8601).splitlines() if x.startswith('actual_argv\t')]
    cmd=[ast.dump(a.value) for a in ast.walk(ast.parse(txt(21))) if isinstance(a,ast.Assign)
         and isinstance(a.targets[0],ast.Name) and a.targets[0].id=='cmd' and
         isinstance(a.value,ast.List) and '--script' in ast.unparse(a.value)]
    check('unique protected child argv', (len(argv),len(cmd)),(1,1))
    check('exact child command expression',cmd[0]==ast.dump(ast.parse(argv[0],mode='eval').body),True)
    print('Old script and wrapper are cited solely from the order, never read. No role, account or process is authenticated here.')
    parts=[json.loads((R/('calls'+str(k)+'.json')).read_bytes()) for k in range(1,6)]
    calls=parts[0]
    for part in parts[1:]:
        check('same command prefix',calls['common']==part['common'],True)
        calls['calls'].extend(part['calls'])
    check('checked local receipt','exit=0' in txt(8609).splitlines(),True)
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
    check('submitted commands',actual,[(i,0) for i in range(1,34)])
    check('local python',[n for n,p in enumerate(scripts,1) if re.search(r'(?i)(?:^|;)\s*python\b',p)],[32])
    before,after=scripts[31].split('python -IB')
    check('pre/post pinned',all(sources[i][1] in before and sources[i][1] in after
                                for i in (8600,8602,8603,8606,8607)),True)
    bad_cmd=re.compile(r'(?im)(?:^|[;{}|\n&])\s*(?:remove-item|clear-content|set-content|rm|erase|del|rmdir|rd|ren|move-item|mv|copy-item|cp|git|ssh|scp|sftp|rsync|curl|invoke-webrequest|invoke-command|start-process|stop-process|taskkill|kill|icacls|set-acl|chmod|sudo|bash|cmd|powershell|pwsh|iex|invoke-expression)\b|(?:^|\s)>>?\s')
    operators=[]
    # PowerShell single-quoted literal to the immediate right of -match or -notmatch.
    # Retain every raw candidate; pipes in the literal belong to the regex grammar.
    rx_argument=re.compile(r"(?i)\$_\s+-(?:not)?match\s+('(?:[^']|'')*')")
    for i,p in enumerate(scripts,1):
        spans=[lit.span(1) for lit in rx_argument.finditer(p)]
        for m in bad_cmd.finditer(p):
            quoted=any(left<m.start() and m.end()<right for left,right in spans)
            print('PS candidate',i,m.span(),repr(m.group()),'literal regex argument',quoted)
            if not quoted:
                operators.append((i,m.group()))
    check('PS destructive or transport',operators,[])
    bad=[]
    imports=[]
    deny={'unlink','rmdir','remove','rmtree','system','kill','Popen','popen','rename','run','replace_file',
          'connect','socket','urlopen','write_text','write_bytes','chmod','chown','startfile','execv',
          'spawn','send','sendall','request','get_sd','my_user','open_token','supervise','send_once'}
    for f in (D/'check_past_q7.py',D/'check_past_q7_r2.py',D/'wf_past_q7.py'):
        for node in ast.walk(ast.parse(f.read_bytes())):
            if not isinstance(node,ast.Call):
                continue
            op=getattr(node.func,'attr',getattr(node.func,'id',''))
            if op in deny:
                bad.append((f.name,node.lineno,op))
            if op in ('open_root','mkdir','open','duplicate','close','exec','eval','read_bytes','read_text','import_module'):
                print('reviewed operation',f.name,node.lineno,op)
                if (f.name not in ('check_past_q7.py','check_past_q7_r2.py') or op not in ('open','read_bytes')
                    or (op=='open' and getattr(node.args[0],'value',None)!='x')):
                    bad.append((f.name,node.lineno,op))
            if op=='import_module':
                imports.append((f.name,ast.unparse(node.args[0])))
    check('new code prohibited calls',bad,[])
    check('dynamic import sites',imports,[])
    print('PC only. Import lock and new callback checked. No A23 active code. No production process, field or resource opened.')
    print('Limits: executable PS text excluding inert literals, new AST only. Excludes audit tail, system internals and transitive definitions. No server or log access.')
    print('PASS 29Q7 LOCAL AUDIT')


if __name__=='__main__':
    with (R.parent/'audit_detail'/'records'/'audit_q7_r2.txt').open('x',encoding='utf-8',newline='\n') as out:
        with redirect_stdout(out),redirect_stderr(out):
            try: scan()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
