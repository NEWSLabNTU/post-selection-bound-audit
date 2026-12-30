"""One local document-reference change, no communication or operational action."""
import pathlib,hashlib,re,json,traceback,difflib,os,sys
from pathlib import Path
T=Path.cwd()
X=Path(__file__).resolve().parent
R=X/'records'
P=T/'cl_mainline_coord_resume_20261226/takeover'
N='RESOLVE_CARD27_DENSE118_PLAN_20261227'
O='CARD27_EXEC118.md'
NEW='CARD27_SLOTPLAN118.md'
S='01a2747b-aabd-7103-94aa-b78314d8e14e'
def src(f):return f.read_text(encoding='utf-8-sig')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def check(label,got,want=True):
    print(label,'expected',want,'observed',got,file=out,flush=True)
    if got!=want:raise ValueError(label)
def rel(f):return 'T5\\'+str(f.relative_to(T))
def put(p,s):
    with p.open('xb') as w:w.write(s.encode('utf8'))
def diff(a,b,s,t):
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=s,tofile=t))
def links(s):
    return [(int(n),k,T/f,h) for n,k,f,h in re.findall(r'^C([0-9]+) \| (sha|exec) \| T5\\([^|]+?) \| ([a-f0-9]{64})$',s,re.M)]
def verify():
    p=P/(N+'.md')
    rc=P/('CLAIMS_'+N+'.txt')
    check('adjacent',sha(rc),'41864958d40249d4607e24a1d57fb7e09a35e7527fd60a0508b0e9d5b1b99459')
    check('original',sha(p),'42b150c481667060862c9956b718b36b6f50795383d1af8455239a88f32fad19')
    check('end',src(rc).rstrip().splitlines()[-1],'RESULT: PASS')
    check('pass for exact page','draft sha256 after fill: '+sha(p) in src(rc))
    rows=links(src(p))
    check('direct all',len(rows),13)
    check('direct distinct',len(set(x[0] for x in rows)),13)
    m={}
    for i,k,f,h in rows:
        check('C%d path'%i,f.is_relative_to(T) and f.resolve(strict=True)==f and f.is_file() and k=='sha')
        check('C%d ref'%i,sha(f),h)
        check('C%d vetted'%i,'expected '+h+' | observed '+h+' | MATCH' in src(rc))
        m[i]=f
    check('same owner and role',json.loads(src(m[2002]))['userMessage']=='01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc' and all(json.loads(src(m[i]))['thread']==S for i in (2200,2204,2205,2209)))
    check('prior handoff',json.loads(json.loads(src(m[2208]))['sent'][0]['text'])=={'threadId':S,'turnId':json.loads(src(m[2209]))['turn']})
    check('original assigned status',json.loads(src(m[2208]))['role']=='denseowner' and '原号未耗' in json.loads(src(m[2209]))['text'])
    check('physical holds',src(R/'step0.txt').splitlines()[-2:]==['verify_admin pre expected True observed False','HOLD ValueError line 24'] and src(R/'step0.post').startswith('script_plan_same=True rc=1') and src(R/'gate.exit').strip()=='1')
    check('honour closed preflight',src(R/'step0_hex2.txt').rstrip().endswith('PC_STEP0_PASS') and src(R/'step0_hex2.post').startswith('script_plan_same=True rc=0'))
    gate=src(R/'gate.txt')
    check('previous access and version count', 'SUMMARY entries=1489 refusals=0' in gate and 'SUMMARY bound=40 refusals=2' in gate)
    check('prior gate just two version flags',sorted(line.split()[1:3] for line in gate.splitlines() if line.startswith('REFUSE ')),[['C26','step0.plan'],['C30','readback.plan']])
    old=src(X/O)
    check('unfilled preserved draft',sha(X/O),sha(R/'original_draft.md'))
    check('previously verified original draft in prior record','draft copy expected '+sha(X/O)+' observed '+sha(X/O) in src(R/'step0_hex2.txt'))
    original=links(old)
    check('original ordered claims',[r[0] for r in original],list(range(1,41)))
    files={i:f for i,k,f,h in original}
    check('reference boundaries',[files[i].name for i in (25,26,27,28,29,30)],['step0_hex2.py','step0.plan','terminal.py','terminal.plan','readback_hex2.py','readback.plan'])
    check('runtime authority and request',files[1]==m[2201] and files[2]==m[2202] and [(i,f.name) for i,k,f,h in original if k=='exec']==[(11,'CARD27_fixed_02.sh'),(12,'n0_118.py')] and original[10][3]=='a7a4ebcd4675c5dd9db049ed1e945818323a55d2efc27b9aa9ba9a3b95c28cf4')
    for i,k,f,h in original:check('retained original C%d'%i,sha(f),h)
    for n in ['step0','readback','step0_hex','readback_hex','step0_hex2','readback_hex2','terminal']:
        prior=src(R/(n+'.pre')).splitlines()
        check(n+' preserved local identities',[sha(X/(n+extension)) for extension in ('.py','.plan')],prior)
    # The pre-existing earlier evidence already establishes the hexadecimal comparisons.
    for n in ('step0','readback'):
        orig=src(X/(n+'.py')); active=src(X/(n+'_hex2.py'))
        check(n+' stored line delta',diff(orig,active,n+'.py',n+'_hex2.py')==src(R/(n+'_hex2.py.diff')))
        t0=src(X/(n+'.plan'));t2=src(X/(n+'_hex2.plan'))
        put(R/(n+'_plans.diff'),diff(t0,t2,n+'.plan',n+'_hex2.plan'))
        check(n+' explicit plan lineage',n+'.plan' in t2 and 'step0_hex2.txt' in t2 and '3.9.13' in t2)
    a=src(X/'step0.py')
    b=src(X/'step0_hex2.py')
    check('static equality of retained original checks',a.split("    for key in ('verify_admin','review_card'):")[0].replace('def submit():','def prior_checks_as_issued():')==b.split('def submitted_baseline():')[0])
    mark="        check(key+' post',"
    suffix=a[a.index(mark):].replace("29:X/'readback.py'","29:X/'readback_hex2.py'").replace("R/'step0.txt').open('x'","R/'step0_hex2.txt').open('x'")
    check('static unaltered request, data-free controls and target code',suffix==''.join(line for line in b[b.index(mark):].splitlines(True) if not line.startswith("        'Hex disposition RESOLVE_CARD27_DENSE118_HEX_20261227")))
    check('continued local logic explicitly framed',all(v in b for v in ('submitted_baseline()','verify_admin pre expected True observed False','[a-fA-F0-9]{64}', 'flags=re.ASCII','bytes.fromhex(expected)','current,original)',"for key in ('verify_admin','review_card'):",'for index,(field,ext) in enumerate(')))
    check('static readback delta scope',src(X/'readback_hex2.py')==src(X/'readback.py').replace("R/'step0.txt'","R/'step0_hex2.txt'").replace("R/'step0.post'","R/'step0_hex2.post'"))
    # The original page was rejected before commit. Pin a distinct page and new local gate log.
    for oldname,newname in (('readback_hex2','doc_read27'),('terminal','doc_end27')):
        code=src(X/(oldname+'.py'))
        updated=code.replace('CARD27_EXEC118','CARD27_SLOTPLAN118').replace("R/'gate.txt'","R/'docgate.txt'").replace("R/'gate.exit'","R/'docgate.exit'").replace("R/'original_draft.md'","R/'slot_draft.md'")
        if oldname=='readback_hex2':
            updated=updated.replace('SUMMARY bound=40 refusals=0','SUMMARY bound=90 refusals=0').replace('len(claims),40)','len(claims),90)').replace('list(range(1,41))','list(range(1,91))')
        check('corresponding evidence pointers '+newname,src(X/(newname+'.py'))==updated)
        put(R/(newname+'.diff'),diff(code,updated,oldname+'.py',newname+'.py'))
    additions=[
        X/'step0.plan',X/'readback.plan',X/'step0.py',X/'readback.py',R/'step0.txt',R/'step0.post',R/'step0_hex2.txt',R/'step0_hex2.post',R/'step0.pre',R/'step0_hex2.pre',
        R/'readback.pre',R/'readback_hex2.pre',R/'step0_hex2.py.diff',R/'readback_hex2.py.diff',R/'step0_plans.diff',R/'readback_plans.diff',R/'gate.txt',R/'gate.exit',X/O,R/'original_draft.md',
        m[2206],m[2207],p,rc,R/'diagnose_local.txt',R/'case.txt',R/'earlier_tool.json',R/'case.post',X/'doc_read27.py',X/'doc_end27.py',
        R/'doc_read27.diff',R/'doc_end27.diff',Path(__file__),X/'plan_map.plan',R/'hex_decision.txt',R/'hex_editorial.txt',R/'hold_premises.txt',R/'hex_stop.txt',X/'step0_hex.plan',X/'readback_hex.plan',
        R/'step0_hex.pre',R/'readback_hex.pre',R/'terminal.pre',X/'case.py',X/'diagnose_local.ps1',X/'doc_read27.plan',X/'doc_end27.plan',R/'doc_read27.pre',R/'doc_end27.pre',R/'care.post']
    check('supplement identities',len(additions),50)
    files.update({26:X/'step0_hex2.plan',30:X/'readback_hex2.plan'})
    files.update(dict(enumerate(additions,41)))
    check('ordered unique total',len(set(files.values())),90)
    for i,path in files.items():
        check('bound regular file C%d'%i,path.is_relative_to(T) and path.is_file() and path.resolve()==path)
    check('approved current plan pair',all(sha(files[plan])==src(R/(name+'.pre')).splitlines()[1] and sha(files[plan-1])==src(R/(name+'.pre')).splitlines()[0] for plan,name in ((26,'step0_hex2'),(30,'readback_hex2'))))
    check('unspent same role',not any(os.path.lexists(R/a) for a in ('CARD27_118_custody_01.txt','console.txt','wrapper.exit','readback.txt','terminal.txt','docgate.txt','docgate.exit')) and not any(f.name.casefold().startswith('card27') for f in (files[12].parent.parent/'records').iterdir()))
    for name in ('doc_read27','doc_end27'):
        check('local document tools precommit '+name,src(R/(name+'.pre')).splitlines()==[sha(X/(name+e)) for e in ('.py','.plan')])
    fence=chr(96)*3
    first,body=old.split(fence+'access\n')
    access,_=body.split(fence+'\n'+fence+'claims\n')
    declarations=[
        'The original order and both local dispositions govern this amended page. Original local checks retained with their consecutive receipts. No authority for a further field request [C01][C02][C61][C62][C63][C64][C91].',
        'C25 and C26 are the effective preflight source and plan with the prior completed evidence C47, C48 and C50. C29 and C30 are the effective readback source and plan with C52. Earlier C41 and C42 are historical records, not operative plans [C25][C26][C29][C30][C41][C42][C47][C48][C50][C52].',
        'For this separate document the administrative readers are C69 from C29 and C70 from C27. The differences are the new document references and expanded claim inventory. Use the same acceptance tests, custody record, original request and transport [C69][C70][C71][C72][C27][C28][C29][C30][C83][C86][C87][C88][C89][C91][C92].',
        'The first local rejection and case diagnosis remain recorded. The second rejection preceded any station command. The draft source, local references, plans, intermediate editions and complete line differences stay within custody [C43][C44][C45][C46][C49][C51][C53][C54][C55][C56][C57][C58][C59][C60][C65][C66][C67][C68][C73][C74][C75][C76][C77][C78][C79][C80][C81][C82][C84][C85][C90].',
        'SUPERSEDED-OK step0.plan Historical C41 documents the initial precommit and first refusal. C26 step0_hex2.plan governs the preserved preflight [C41][C26][C45][C49][C50].',
        'SUPERSEDED-OK readback.plan Historical C42 documents the initial readback wording and former input names. C30 readback_hex2.plan governs the readback [C42][C30][C51][C52].',
        'SUPERSEDED-OK step0_hex.plan C79 records the unexecuted intermediate syntax draft. The performed edition uses C26 [C79][C26][C76].',
        'SUPERSEDED-OK readback_hex.plan C80 records the matching unused draft. The operative plan is C30 [C80][C30][C76].',
        'SUPERSEDED-OK step0.py Historical C43 gives the first stopped comparison. C25 is the successor [C43][C25][C53].',
        'SUPERSEDED-OK readback.py Historical C44 gives the pre-disposition record references. C29 supplies the revised mapping [C44][C29][C54].',
        'SUPERSEDED-OK step0.txt Historical C45 is the required original rejection. C47 proves the authorized continuation [C45][C47].',
        'SUPERSEDED-OK step0.post Historical C46 records the first return. C48 records the continuation [C46][C48].',
        'SUPERSEDED-OK step0.pre Historical C49 preserves the earlier precommit. C50 binds the effective pair [C49][C50].',
        'SUPERSEDED-OK readback.pre Historical C51 documents former readback inputs. C52 binds the revised pair [C51][C52].',
        'SUPERSEDED-OK step0_hex.pre Historical C81 concerns the unused intermediate. C50 binds the effective source and plan [C81][C50].',
        'SUPERSEDED-OK readback_hex.pre Historical C82 concerns the unused intermediate. C52 binds the effective source and plan [C82][C52].']
    a=access.splitlines()
    pc=[v for v in a if not v.startswith('READ | pc | ')]
    check('old access shape',len(a),1489)
    check('PC protected write identities',len([v for v in pc if v.startswith('WRITE | pc | ')]),2)
    rows=pc[:2]+['READ | pc | '+rel(f) for f in files.values()]+pc[2:]
    check('same access except PC source and evidence identities',[u for u in rows if not u.startswith('READ | pc | ')]==pc)
    suffix=['C%02d | %s | %s | %s'%(i,'exec' if i in (11,12) else 'sha',rel(f),sha(f)) for i,f in files.items()]+['C91 | plan | CARD27.active','C92 | plan | CARD27.terminal']
    amended=first+'\n'.join(declarations)+'\n'+fence+'access\n'+'\n'.join(rows)+'\n'+fence+'\n'+fence+'claims\n'+'\n'.join(suffix)+'\n'+fence+'\n'
    check('no displaced identity',[i for (i,k,f,h),(j,l,p2,g) in zip(original,links(amended)) if (i,k,f,h)!=(j,l,p2,g)],[26,30])
    check('all 90 identities',len(links(amended)),90)
    check('same literal invocation',[x for x in old.splitlines() if x.startswith('python ')]==[x for x in amended.splitlines() if x.startswith('python ')])
    check('all station names unchanged',[x for x in old.splitlines() if ' | 118 | ' in x]==[x for x in amended.splitlines() if ' | 118 | ' in x])
    put(R/'slot_page.diff',diff(old,amended,O,NEW))
    put(R/'slot_draft.md',amended)
    put(X/NEW,amended)
    check('separate execution page',sha(X/NEW),sha(R/'slot_draft.md'))
    print('PLAN_REFERENCE_PASS',file=out)
with (R/'plan_map.txt').open('x',encoding='utf8') as out:
    try:verify()
    except Exception as e:
        print('HOLD',type(e).__name__,'line',traceback.extract_tb(e.__traceback__)[-1].lineno,file=out)
        raise SystemExit(1)
