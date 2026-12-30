"""CARD27 WF142. PC text/byte review only. No import or invocation of the transport."""
import ast
import hashlib
import json
import re
import traceback
from contextlib import redirect_stdout, redirect_stderr
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=HERE.parent
ROOT=BASE.parent
TK=ROOT/'cl_mainline_coord_resume_20261226/takeover'
ORDER=TK/'PREP_CARDS_AND_NONLABEL_ID_20261227.md'
ADJ=TK/('CLAIMS_'+ORDER.stem+'.txt')
ROLE='01a26fb5-7104-7da0-8102-6bb476b7b4fa'
ROLL=Path.home()/'.codex/sessions/2026/12/13'/('rollout-2026-12-13T22-01-31-'+ROLE+'.jsonl')
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(tag,x,y):
    print(tag,'observed',repr(x),'expected',repr(y),flush=True)
    if x!=y:raise ValueError(tag)
def take(p,h,tag):
    b=p.read_bytes()
    eq(tag+' '+str(p.relative_to(ROOT)),sha(b),h)
    return b
def proof(name,body,receipt):
    lines=receipt.decode('utf8').splitlines()
    eq(name+' receipt L2',lines[1],'draft sha256 after fill: '+sha(body))
    eq(name+' final',lines[-1],'RESULT: PASS')
def sources():
    c=take(ADJ,'c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22','premise 0')
    d=take(ORDER,'7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','premise 0-2')
    proof('CARD27',d,c)
    r={}
    for line in d.decode().splitlines():
        if ' | sha | ' not in line:continue
        n,_,p,h=line.split(' | ')
        purpose='premise 0-1' if n in ('C13','C1800','C1925','C2002','C2003','C2004','C2008','C2010','C27') else 'context SHA only'
        raw=take(ROOT/p[3:],h,purpose+' '+n)
        if n in ('C13','C1925','C2002','C2003','C2004','C2008','C2010'):r[n]=raw
        else:r[n]=None
    eq('source IDs',len(r),19)
    proof('four roles',r['C2003'],r['C2004'])
    eq('admin check C2010',r['C2010'].decode('utf8').splitlines()[-1],'RESULT: PASS')
    owner=json.loads(r['C2002'].decode())
    eq('C2002 message',owner['userMessage'],'01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
    first=json.loads(owner['raw'].splitlines()[1])[0]
    eq('CARD27 only',first['answer'],'同意，代转这次只读清点')
    eq('subject','原岗只读核对卡和磁盘余量' in first['question'],True)
    eq('scope','不启动实验，不占卡' in first['question'],True)
    eq('coordinator','Wayformer nuPlan（142）' in r['C13'].decode(),True)
    eq('line 4','原 Wayformer nuPlan 岗只备 142 的 CARD27 卡盘' in d.decode().splitlines()[11],True)
    row,=[a for a in json.loads(r['C2008']) if a['role']=='wf142']
    eq('role and earlier snapshot only',(row['id'],row['status']),(ROLE,'completed'))
    eq('role mismatch in memory',dict(row,id='foreign')['id']==ROLE,False)
    return r
def main():
    r=sources()
    job=take(BASE/'DISPATCH_WF_NUPLAN_142_20261222.md','760be3e116f1096c94e4201c074cac1bee4dbfcebea8b46118eb754326bf95d6','premise 1')
    proof('prior route',job,take(BASE/'CLAIMS_DISPATCH_WF_NUPLAN_142_20261222.txt','7fa6e0cd31e293c2ece80efb1213f290f8100d1bb07f9f3a8bd31a519045894f','premise 1'))
    rel=take(BASE/'RELEASE_WF_NUPLAN_FORMAL_20261222.md','e2f1950fd85f4171dd37d7e27f7e9a9466014c3a349cfc6e83c831e0682ac9a2','premise 1')
    proof('prior volume',rel,take(BASE/'CLAIMS_RELEASE_WF_NUPLAN_FORMAL_20261222.txt','9f2646d3111eede0b0b5db0211f562f6c3c5f84eb1133fd5ecd03153819a990a','premise 1'))
    eq('volume L14','142 的 '+chr(96)+'/tmp3'+chr(96) in rel.decode().splitlines()[13],True)
    old=take(BASE/'exec/OWNER_WF142_01.txt','6e1a8e7ade5b870bbf5a06ce3f180d7248c35dd4629130bc142ecb16f4e91bf7','premise 1')
    eq('prior limit','止于三份正式账在 241 收齐核完' in old.decode(),True)
    original=take(BASE/'exec/REPORT_WF_NUPLAN_142_20261225.md','39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012','premise 1')
    proof('prior report',original,take(BASE/'exec/CLAIMS_REPORT_WF_NUPLAN_142_20261225_2.txt','8ace4164121efb99964887d053d74c0ce9f65e2a4379133c2638cb9d55b35b50','premise 1'))
    for n in ('C03','C04'):
        p,h=next(x for x in original.decode().splitlines() if x.startswith(n+' | sha | ')).split(' | ')[2:]
        take(ROOT/p[3:],h,'context old timing')
    supp=take(BASE/'exec/REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.md','a640a1bdefa9c43bf12e4acbac08501d98e7a6315e3e649bc0e5319e3acf59ef','premise 1')
    proof('prior closure',supp,take(BASE/'exec/CLAIMS_REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.txt','affcde86b6544043d38c487cb88044b19b23492ec3448fa55f090c59bdef3a93','premise 1'))
    eq('historical only','三份正式账核收完成' in supp.decode().splitlines()[10],True)
    scope=take(ROOT/'cl1330_keyan10/wf/approval22/issue13_r3/SCOPE13.md','88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031','premise 1')
    owner=take(ROOT/'cl_mainline_operations_20261222/WF7B_USER_20261222.txt','abf252bd36a32687fcc00b1b1460912ce6189419e70ff670d13a7037cf67428e','premise 1')
    eq('owner historical subject','142 指定 GPU0 MIG' in owner.decode().splitlines()[2],True)
    for text in ('GPU0，7g.40gb，GI 与 CI 均为 0','允许共享，按当次需要核实可用显存，无空卡条件'):
        eq('scope L66 '+text,text in scope.decode().splitlines()[65],True)
    entry,h=next(x for x in job.decode().splitlines() if x.startswith('C01 | exec | ')).split(' | ')[2:]
    eq('earlier entry',entry,r'T5\cl471_wayformer_training\remote\ssh142.py')
    code=take(ROOT/entry[3:],h,'premise 1-2 route source only')
    def hosts(b):
        return ast.literal_eval(next(n.value for n in ast.parse(b).body
            if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='HOSTS'))
    eq('ssh142.py only',hosts(code),{'10.2.15.142'})
    eq('C1925 excludes 142','10.2.15.142' in hosts(r['C1925']),False)
    b=take(HERE/'card27_142.sh','df59daa9969319b4edcd2362a6a84790dbbe01b65e9dead2a14e0ad8c6780f96','premise 2 draft only')
    text=b.decode('ascii')
    expect=['nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv || exit $?',
            'LC_ALL=C df -B1 --output=avail,iavail /tmp3']
    eq('literal lines',text.splitlines(),expect)
    eq('LF wire',b'\r' in b,False)
    eq('other GPU rejected in memory',text.replace(' -i 0 ',' -i 1 ').splitlines()==expect,False)
    eq('other volume rejected in memory',text.replace('/tmp3','/').splitlines()==expect,False)
    for n in ast.parse(code).body:
        if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None) in ('DENY','RM'):
            eq(n.targets[0].id+' static match',re.search(ast.literal_eval(n.value.args[0]),text) is not None,False)
    print('TOOLS PC only. No command send, transport invocation, session listing on host, resource measurement or original-order restart.')
    print('Background source reads only exec/site/gpu142.sh, mig142.sh, probe142_01-04.sh, quick142*.sh, prior WALK, EVIDENCE. Not used as a request.')
    print('Premises 0-2 and tools',[(n,sha((HERE/n).read_bytes())) for n in ('check_pc.py','PLAN.md','card27_142.sh')])
    print('Tools research-core, research-analysis, ENVIRONMENT and v6. Source of command scan',ROLL)
    start=17672
    flags=[];calls=0;finish=0
    forbidden=set('rm del erase remove-item rmdir rd mv move move-item rename-item clear-content set-content stop-process kill taskkill shutdown scp ssh ssh.exe curl invoke-expression invoke-webrequest git'.split())
    with ROLL.open('rb') as f:
        for i,line in enumerate(f,1):
            if i<start:continue
            if not line.endswith(b'\n'):break
            finish=i
            obj=json.loads(line)
            if obj.get('type')!='response_item':continue
            item=obj['payload']
            if item.get('type') not in ('function_call','custom_tool_call'):continue
            q=item.get('input',item.get('arguments',''))
            calls+=1
            shells=re.findall(r'''eval\(load\(['"]local142['"]\)\)\(\x60((?:\\.|[^\x60])*)\x60''',q,re.S)
            heads=[];run=[]
            for cmd in shells:
                heads+=re.findall(r'(?:^|[;\n|&])\s*([a-zA-Z][\w.-]*)',cmd)
                run+=re.findall(r'(?i)\bpython\s+([^;\n]+)',cmd)
            bad=[k for k in heads if k.lower() in forbidden]
            if bad:flags.append((i,bad))
            drafts=re.findall(r'''eval\(load\(['"]add142['"]\)\)\(['"]([^'"]+)['"]''',q)
            print(i,sha(q.encode()),'heads',heads,'PC',run,'add',drafts,'flags',bad)
    print('Codex scope',start,finish,'calls',calls)
    eq('listed dangerous command heads',flags,[])
    print('Manual limits: command heads inside the local142 shell helper, no recursive package or alias audit. Assembly and PC gate after cutoff. No SSH logs or server commands.')
    print('PASS PC SCOPE ONLY')
if __name__=='__main__':
    (HERE/'records').mkdir()
    with (HERE/'records/check_pc.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
