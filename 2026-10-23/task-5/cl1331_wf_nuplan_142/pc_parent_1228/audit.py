"""Read this session's tool inputs and prior assistant final messages only.
Produce administrative provenance, a new-file diff and a bounded command scan.
No raw message text, traceback from another task or service data in the report.
"""
import ast
import contextlib
import difflib
import hashlib
import json
from pathlib import Path
import re
import traceback

D = Path(__file__).resolve().parent
R = D/'records'
T5 = D.parents[1]
THREAD = '01a26fb5-7104-7da0-8102-6bb476b7b4fa'
SOURCE = Path.home()/'.codex/sessions/2026/12/13'/('rollout-2026-12-13T22-01-31-'+THREAD+'.jsonl')
ID = 'DISPATCH_WF142_PARENT_JOIN_PC_20261228'
CURRENT = '2026-12-27T16:44:00'
B4 = re.compile(r'同首选|同模态上界|H_same_mode|\bH_same\b|top1_same|同模式上界',re.I)
BAD = {'remove-item','clear-content','remove-itemproperty','del','erase','rmdir','rd','rm',
       'move-item','mv','ren','format-volume','format','remove-psdrive','stop-process',
       'kill','taskkill','start-process','start-job','shutdown','start-service','stop-service',
       'sudo','ssh','sftp','scp','invoke-webrequest','invoke-expression','curl','iwr','iex',
       'invoke-command','enter-pssession','git','robocopy','rsync','set-content','copy-item'}
DCALL = {'unlink','remove','rmdir','rmtree','rename','system','popen','Popen','execve',
         'kill','killpg','send_signal','startfile','terminate','move','copyfile','connect','urlopen'}
SHA = lambda b:hashlib.sha256(b).hexdigest()


def eq(k, got, expected):
    print(k,'observed',got,'expected',expected,flush=True)
    if got != expected:
        raise AssertionError(k)


def session():
    start = None
    calls, finals, mentions = [], [], []
    partial = 0
    with SOURCE.open('rb') as fh:
        limit = SOURCE.stat().st_size
        n = 0
        while fh.tell() < limit:
            raw = fh.readline(limit - fh.tell())
            n += 1
            if not raw.endswith(b'\n'):
                partial += 1
                break
            if b'"type":"response_item"' not in raw[:180]:
                continue
            if not any(k in raw[:225] for k in (b'"type":"message"', b'"type":"custom_tool_call"',
                                                   b'"type":"function_call"')):
                continue
            x = json.loads(raw)
            p = x['payload']
            if p['type'] == 'message':
                if p.get('role')=='assistant' and p.get('phase')=='final_answer' and x['timestamp']<CURRENT:
                    finals.append(n)
                    if any(B4.search(v.get('text','')) for v in p.get('content',[])):
                        mentions.append(n)
                if start is None and (ID.encode() in raw or '接办新工程单'.encode() in raw):
                    start = n
            elif x['timestamp'] >= CURRENT and p['type'] in ('custom_tool_call','function_call'):
                calls.append((n,p.get('name','?'),p.get('input',p.get('arguments',''))))
    print('own Codex source',SOURCE.name,'UTC lower time bound',CURRENT,'event marker',start,
          'last complete L',n-partial,'partial tail omitted',partial)
    print('B4 earlier assistant finals only observed count',len(finals),
          'matching L',mentions,'expected observation only, no inference about private fields')
    eq('actual commands available',bool(calls),True)
    print('scan L',calls[0][0],n-partial,'calls',len(calls))
    danger=[]
    print('flag shell command heads',','.join(sorted(BAD)))
    for line, name, v in calls:
        if not isinstance(v,str):
            v = str(v)
        parts=[]
        # Inspect shell segments only. Do not interpret patch text or regex literals as commands.
        for m in re.finditer(r'(?:local142.{0,8}\(|\bcmd:\s*load\(.init142.\)\s*\+)\s*'+chr(96)
                             +'(.*?)'+chr(96), v, re.S):
            parts.append(m.group(1))
        if not parts and 'cmd:' in v and 'apply_patch' not in v and 'putpar' not in v:
            parts.append(v)
        heads=[]
        for part in parts:
            part=re.sub(r'''"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*' '''.strip(), '', part)
            heads += re.findall(r'(?:^|[;\n|{&])\s*([A-Za-z][\w-]*)',part)
        danger.extend((line,w) for w in heads if w.lower() in BAD)
        edits = re.findall(r'''putpar['"]\)\)\(\s*['"]([^'"]+)''',v)
        edits += re.findall(r'\*\*\* (?:Add|Update|Delete) File: ([^\r\n]+)',v)
        kind = ('draft' if edits else 'shell' if parts else 'tool/definition/manual')
        print('L',line,name,kind,SHA(v.encode())[:16],','.join(heads) or '-',','.join(edits) or '-')
    eq('listed shell risk hits', danger, [])
    print('manual boundary: literal commands only, not nested interpreter or imported package behavior; '
          'helper definitions, nonliteral shell, edits and tool orchestration require manual attribution.')


def main():
    session()
    print('AST calls checked', ','.join(sorted(DCALL)))
    diff=[]
    for f in ('parent.py','sample.py','exercise.py','sources.py','audit.py'):
        data=(D/f).read_bytes()
        tree=ast.parse(data)
        heads=[(getattr(x.func,'attr',getattr(x.func,'id','')),x.lineno)
               for x in ast.walk(tree) if isinstance(x,ast.Call)]
        print('tool',f,SHA(data),'dynamic compilation and calls',
              [(k,line) for k,line in heads if k in ('compile','exec','eval','__import__')])
        eq('listed destructive/remote calls '+f,[(k,i) for k,i in heads if k in DCALL],[])
        if f in ('parent.py','sample.py','exercise.py'):
            diff.extend(difflib.unified_diff([],data.decode().splitlines(True),
                        fromfile='/dev/null',tofile='b/pc_parent_1228/'+f))
    with (D/'parent.diff').open('x',encoding='utf8',newline='\n') as out:
        out.writelines(diff)
    print('premises per object, numbering refers to the delivery report')
    tk=T5/'cl_mainline_coord_resume_20261226/takeover'
    for f in (ID+'.md','CLAIMS_'+ID+'.txt'):
        print('前提 §0',f)
    for row in (tk/(ID+'.md')).read_text(encoding='utf8').splitlines():
        if ' | sha | ' not in row:
            continue
        key,_,path,_=row.split(' | ')
        role=('前提 §1/2' if key in ('C2763','C2764','C2765','C2772') else
              '前提 §3' if key=='C2003' else
              '前提 §0' if key in ('C13','C27','C1800','C2591','C2592','C2700','C2713','C2714','C2770','C2771')
              else '背景 §0')
        print(role,key,path)
    imports={line.split(' observed ')[0].replace('/','\\') for line in
             (R/'exercise.txt').read_text(encoding='utf8').splitlines()[:25]}
    for row in (D.parent/'pc_join_1226/pins.tsv').read_text(encoding='utf8').splitlines():
        n,path,_=row.split('\t')
        print('前提 §1/2' if path[3:] in imports else '背景 §0 sha only',n,path)
    for i in ('C11','C28'):
        text=(tk/'FOUR_ROLES_20261226_2030.md').read_text(encoding='utf8')
        for row in text.splitlines():
            if row.startswith(i+' | sha | '):
                print('前提 §3',i,row.split(' | ')[2])
    for f in ('PROPERTIES.md','ACCEPTANCE.md','sources.py','records/sources.txt','parent.py',
              'sample.py','exercise.py','records/exercise.txt','parent.diff','audit.py','records/scan.txt'):
        print('前提 §1/2' if f in ('parent.py','sample.py','exercise.py','records/exercise.txt','parent.diff')
              else '工具 §4' if 'scan' in f or f=='audit.py' else '前提 §0',f)
    print('工具 own rollout, release-07 research-core and research-analysis, PowerShell, Python, numpy, '
          'apply_patch, v6 gate_all.py + README_v6.md. No live evidence assumed.')


if __name__=='__main__':
    with (R/'scan.txt').open('x',encoding='utf8') as out, contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            main()
        except Exception:
            traceback.print_exc()
            raise
