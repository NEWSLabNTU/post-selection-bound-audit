"""Bounded Codex command and file scan, current PC last task only + previous manual gaps."""
from pathlib import Path
import re,hashlib,ast,contextlib,json,difflib,traceback
D=Path(__file__).resolve().parent
R=D/'records'
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
F=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
SHELL=set('remove-item clear-content set-content copy-item move-item rename-item del erase rmdir rd rm move mv ren format stop-process kill shutdown start-process sudo ssh scp sftp iex invoke-command invoke-expression invoke-webrequest curl wget git robocopy rsync'.split())
API=set('remove unlink rmtree rmdir kill killpg send_signal move copyfile rename execve Popen popen system urlopen connect startfile terminate run'.split())
files=('status5.py','verify5.py','diag5.py','verify5_r2.py','scan5.py')
WORK='OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228'


def eq(label,x,y):
    print(label,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(label)


def scan():
    calls=[]
    extras={18826,18842,18942,18951,19077,18915,19001,19040}
    number=0
    with F.open('rb') as f:
        limit=F.stat().st_size
        while f.tell()<limit:
            raw=f.readline(limit-f.tell())
            if not raw.endswith(b'\n'):break
            number+=1
            if number<19092 and number not in extras:continue
            if b'"type":"response_item"' not in raw[:180]:continue
            if b'"type":"custom_tool_call"' not in raw[:220] and b'"type":"function_call"' not in raw[:220]:continue
            row=json.loads(raw)['payload']
            src=row.get('input',row.get('arguments',''))
            calls.append((number,row['name'],str(src)))
    print('source',F.name,'new range 19092 through',number,'complete lines through snapshot. New calls',
          sum(1 for n,_,_ in calls if n>=19092),'extra prior command headers',sorted(extras))
    print('listed shell risk heads',sorted(SHELL))
    hits=[]
    for n,name,src in calls:
        found=[]
        blocks=re.findall(r'(?:local142.{0,8}\(|\bcmd:\s*load\(.init142.\)\s*\+)\s*'+chr(96)
                          +'(.*?)'+chr(96),src,re.S)
        flags=[k for k in ('tools.write_stdin','tools.exec_command','tools.apply_patch','putold5','putlink',
                            'local142','load(','store(') if k in src]
        for cmd in blocks:
            masked=re.sub(r'''"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*' '''.strip(),'',cmd)
            found.extend(re.findall(r'(?:^|[;\n|{&])\s*([A-Za-z][\w-]*)',masked))
            for args in re.findall(r'python -[IBS]+ -X utf8 "[^"]+"',cmd):
                print('local',n,args)
        edits=re.findall(r'''(?:putold5|putlink)['"]\)\)\(\s*['"]([^'"]+)''',src)
        edits.extend(re.findall(r'\*\*\* (?:Add|Update|Delete) File: ([^\r\n]+)',src))
        if n>=19092:
            hits.extend((n,h) for h in found if h.lower() in SHELL)
        print(n,name,hashlib.sha256(src.encode()).hexdigest()[:16],'heads',','.join(found) or 'manual',
              'helpers',','.join(flags),'draft',','.join(edits) or '-')
    eq('listed shell risks',hits,[])
    print('Scope: literal blocks passed to local142 or directly to exec_command with init142. Other helpers,',
          'edits and commands after snapshot covered manually. No inspection of dependency internals.')
    print('listed Python risk names',sorted(API))
    diff=[]
    for name in files:
        raw=(D/name).read_bytes()
        keys=[(ast.unparse(c.func),c.lineno) for c in ast.walk(ast.parse(raw)) if isinstance(c,ast.Call)]
        print('tool',name,hashlib.sha256(raw).hexdigest(),'manual dynamic calls',
              [(k,j) for k,j in keys if k in ('exec','eval','compile','ast.parse')])
        eq('listed AST risks '+name,[(k,j) for k,j in keys if k.split('.')[-1] in API],[])
        if name=='status5.py':
            diff.extend(difflib.unified_diff([],raw.decode().splitlines(True),
                                           fromfile='/dev/null',tofile='b/dev_summary5_pc_1228/status5.py'))
    with (D/'status5.diff').open('x',encoding='utf8',newline='\n') as out:
        out.writelines(diff)
    before=(D/'verify5.py').read_text(encoding='utf8').splitlines(True)
    after=(D/'verify5_r2.py').read_text(encoding='utf8').splitlines(True)
    delta=''.join(difflib.unified_diff(before,after,fromfile='verify5.py',tofile='verify5_r2.py',n=0))
    eq('exact scope of E change',(D/'verify5_r2.diff').read_text(encoding='utf8'),delta)


def sources():
    print('Premises §0–3 and tooling')
    print('前提 §0',WORK+'.md','CLAIMS_'+WORK+'.txt')
    refs={t:p for t,_,p,_ in (l.split(' | ') for l in
          (A/(WORK+'.md')).read_text(encoding='utf8').splitlines() if ' | sha | ' in l)}
    for key in 'C13 C1800 C2003 C2591 C2592 C27 C2878 C3000 C3028 C3030 C3031 C3078 C3082'.split():
        role=('前提 §1' if key in ('C2003','C2878','C3028','C3078','C3082') else
              '前提 §0/2' if key in ('C3030','C3031') else
              '工具 §3' if key in ('C1800','C27') else '背景 §0')
        print(role,key,refs[key])
    print('No C3027 access. No administrative record for an authorized summary body is identified locally.')
    for f in ('SCOPE5.md','PLAN5.md','REQUEST5.json','REASON5.md','PLAN5_r2.md','verify5_r2.diff',
              'status5.py','status5.diff','records/verify5.txt','records/diag5.txt','records/r2/verify5.txt','records/scan5.txt'):
        print('前提 §2/3',f)
    print('工具 §3',files[1:],'PowerShell, Python, apply_patch, Codex rollout, v6 gate_all, release 07 skills')
    print('背景 §0 prior report and PC-only receipt plus previously bound software and administration inputs')
    print('Previous handoff files and gate in evidence_link_pc_1228, including records/gate.txt. No station or data.')
    print('PASS scan, administrative handoff only')


if __name__=='__main__':
    with (R/'scan5.txt').open('x',encoding='utf8') as out,contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        try:
            scan()
            sources()
        except Exception:
            traceback.print_exc()
            raise
