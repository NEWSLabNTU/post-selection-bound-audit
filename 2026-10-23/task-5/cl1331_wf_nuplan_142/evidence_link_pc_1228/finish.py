"""PC handoff, new additive diff and bounded scan of this thread's command input."""
from pathlib import Path
import ast,contextlib,difflib,hashlib,json,re,traceback
D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[1]
TC=T/'cl_mainline_coord_resume_20261226/takeover'
LOCAL=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
ORDER='BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228'
SHA=lambda b:hashlib.sha256(b).hexdigest()
RISK={'remove-item','clear-content','set-content','copy-item','move-item','rename-item','del',
      'erase','rmdir','rd','rm','move','mv','ren','format','stop-process','kill','shutdown',
      'start-process','sudo','ssh','scp','sftp','iex','invoke-command','invoke-expression',
      'invoke-webrequest','curl','wget','git','robocopy','rsync'}
DANGER={'remove','unlink','rmtree','rmdir','kill','killpg','send_signal','move','copyfile',
        'rename','execve','Popen','popen','system','urlopen','connect','startfile','terminate'}
FILES=('service_link.py','toy_read.py','prove_service.py','b4_link.py','check_b4.py','inspect_sources.py','finish.py')


def eq(name,x,y):
    print(name,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(name)


def scan():
    calls=[]
    last=0
    with LOCAL.open('rb') as f:
        limit=LOCAL.stat().st_size
        while f.tell()<limit:
            data=f.readline(limit-f.tell())
            if not data.endswith(b'\n'):break
            last+=1
            if last<18820 or b'"type":"response_item"' not in data[:180]:continue
            if b'"type":"custom_tool_call"' not in data[:220] and b'"type":"function_call"' not in data[:220]:continue
            message=json.loads(data)
            payload=message['payload']
            src=payload.get('input',payload.get('arguments',''))
            if not isinstance(src,str):src=str(src)
            calls.append((last,payload['name'],src))
    print('source',LOCAL.name,'range L18820 through',last,'complete lines through snapshot. Tool calls',len(calls))
    print('risk heads',sorted(RISK))
    hits=[]
    for line,name,src in calls:
        heads=[]
        blocks=re.findall(r'(?:local142.{0,8}\(|\bcmd:\s*load\(.init142.\)\s*\+)\s*'+chr(96)
                          +'(.*?)'+chr(96),src,re.S)
        for cmd in blocks:
            masked=re.sub(r'''"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*' '''.strip(),'',cmd)
            heads.extend(re.findall(r'(?:^|[;\n|{&])\s*([A-Za-z][\w-]*)',masked))
        edits=re.findall(r'''putlink['"]\)\)\(\s*['"]([^'"]+)''',src)
        if 'tools.apply_patch' in src:
            edits.extend(re.findall(r'\*\*\* (?:Add|Update|Delete) File: ([^\r\n]+)',src))
        hits.extend((line,h) for h in heads if h.lower() in RISK)
        print('L',line,name,SHA(src.encode())[:16],'heads',','.join(heads) or 'manual',
              'draft',','.join(edits) or '-')
    eq('shell risk heads',hits,[])
    print('Coverage: literal shell blocks under the local helper; orchestration and previous read waits manual,',
          'not interpreter or imported-library internals. No delegated commands.')
    print('AST risk names',sorted(DANGER))
    diff=[]
    for f in FILES:
        data=(D/f).read_bytes()
        tree=ast.parse(data)
        names=[(ast.unparse(x.func),x.lineno) for x in ast.walk(tree) if isinstance(x,ast.Call)]
        print('tool',f,SHA(data),'review subprocess and dynamic forms',
              [(k,i) for k,i in names if k in ('subprocess.run','exec','compile','eval','ast.parse')])
        eq('listed AST risk '+f,[(k,i) for k,i in names if k.split('.')[-1] in DANGER],[])
        if f in FILES[:5]:
            diff.extend(difflib.unified_diff([],data.decode().splitlines(True),
                                           fromfile='/dev/null',tofile='b/evidence_link_pc_1228/'+f))
    with (D/'interfaces.diff').open('x',encoding='utf8',newline='\n') as dst:
        dst.writelines(diff)


def main():
    scan()
    print('Premises by report section')
    job=TC/(ORDER+'.md')
    print('前提 §0',job.name,'CLAIMS_'+job.stem+'.txt')
    mapping={l.split(' | ')[0]:l.split(' | ')[2] for l in job.read_text(encoding='utf8').splitlines()
             if ' | sha | ' in l}
    for n in '13 1800 2003 2591 2592 27 2878 2879 2880 2881 2883 3000 3022 3023 3024 3028'.split():
        role=('前提 §2' if n in ('2003','3028') else '前提 §1' if n in ('2878','2879','2881','3022','3024')
              else '背景 §0' if n in ('2880','2883','3023') else '前提 §0')
        print(role,'C'+n,mapping['C'+n])
    version=json.loads((D/'VERSIONS.json').read_bytes())
    all_active={i['path'] for i in version.values()}
    for row in (T/mapping['C3022'][3:]).read_text(encoding='utf8').splitlines():
        n,path,h=row.split('\t')
        p=path[3:].replace('\\','/')
        print('前提 §1/2' if p in all_active or n in ('fixture','flow_fixture') else '背景 §2 源码检索',n,path)
    for n in ('three','wire','final','parent'):
        print('前提 §1',n,version[n]['path'])
    print('工具 §4 own thread, PowerShell, Python, numpy, apply_patch and release-07 skills, v6 gate_all.py and helpers')
    for f in ('SCOPE.md','VERSIONS.json','symbols.json','REQUESTS.json','PLAN_SERVICE.md','PLAN_B4.md',
              'records/source.txt','records/service.txt','records/b4.txt','interfaces.diff','records/scan.txt'):
        print('前提',f,'§0/1/2/3/4 by filename')
    print('工具 §1 only new synthetic objects: records/pc_bytes/toy.catalog, primary/prior/forced/bilateral .toy',
          'under their catalog-derived names, and unconfirmed.toy. They contain no study input or outcome.')
    print('C3027 not opened or hashed; its administrative-only classification cannot be guaranteed.')
    request=(D/'REQUESTS.json').read_bytes()
    eq('proposal file',SHA(request),'4ae4701eb877e493c89fd344908e1849752d4248bb20abbbacf742ca2b7a14b7')
    r=json.loads(request)
    eq('no commands or authority',(r['authority'],r['research_reads'],r['orders_to_execute'],r['D']['route']),(None,0,0,None))
    print('PASS administrative handoff only')


if __name__=='__main__':
    with (R/'scan.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
