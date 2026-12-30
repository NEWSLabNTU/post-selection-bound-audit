"""Local administrative verification, no network. Builds the protected execution page."""
import ast,hashlib,json,os,re,sys,traceback
from pathlib import Path,PurePosixPath
T=Path.cwd()
X=Path(__file__).resolve().parent
R=X/'records'
D=X.parent
P=T/'cl_mainline_coord_resume_20261226/takeover'
A=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
K=A/'n0_entry'
G=T/'cl958_reviewer_tools_v6/r3'
F=D/'CARD27_fixed_02.sh'
W=K/'tools/n0_118.py'
RC=R/'CARD27_118_custody_01.txt'
WHO='01a2747b-aabd-7103-94aa-b78314d8e14e'
ORD='ORDER_CARD27_DENSE118_CUSTODY_20261227'
PREP='PREP_CARDS_AND_NONLABEL_ID_20261227'
PIN='a7a4ebcd4675c5dd9db049ed1e945818323a55d2efc27b9aa9ba9a3b95c28cf4'
ARM=('N1_0.1','N1b_0.1','N2_0.01','N2_0.1')
SEEDS=('20261006','20261007','20261008')
sha=lambda x:hashlib.sha256(x).hexdigest()
def check(k,v,w=True):
    print(k,'expected',w,'observed',v,file=log,flush=True)
    if v!=w:raise ValueError(k)
def pin(f,h,label):
    check(label+' local',f.is_relative_to(T) and f.resolve(strict=True)==f and f.is_file())
    b=f.read_bytes()
    check(label+' sha256',sha(b),h)
    return b
def txt(b):return b.decode('utf-8-sig')
def src(f):return txt(f.read_bytes())
def sliceclaims(b):
    return [(int(i),T/p,h) for i,p,h in re.findall(r'^C(\d+) \| (?:sha|exec) \| T5\\([^|]+?) \| ([0-9a-f]{64})\r?$',txt(b),re.M)]
def evidence(b,n):
    [(f,h)]=[(p,d) for i,p,d in sliceclaims(b) if i==n]
    return f,h
def receipt(rc,digest,name):
    raw=txt(rc)
    check(name+' receipt end',raw.rstrip().splitlines()[-1],'RESULT: PASS')
    check(name+' receipt body sha','draft sha256 after fill: '+digest in raw)
def full(name,dh,rh,count):
    r=P/('CLAIMS_'+name+'.txt')
    f=P/(name+'.md')
    rc=pin(r,rh,name+' claims')
    receipt(rc,dh,name)
    b=pin(f,dh,name)
    rows=sliceclaims(b)
    check(name+' direct',len(rows),count)
    check(name+' unique',len({i for i,p,h in rows}),count)
    direct={}
    for i,p,h in rows:
        check('C%d bound receipt'%i,('expected '+h+' | observed '+h+' | MATCH') in txt(rc))
        direct[i]=(p,pin(p,h,'C%d'%i))
    return f,r,b,direct
def submit():
    o,oc,doc,m=full(ORD,'29993e0cd5fabcf4f11d48423f6f16b58e5082018602c9873256bf18dbd21c2a','9c52380f3a97c43081bca63d6ba398d25a61500a3491f213e87d91342032f66f',17)
    p,pc,prep,q=full(PREP,'7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2','c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22',19)
    check('same preparation',m[2011]==(p,prep) and m[2012][0]==pc and q[2002]==m[2002])
    auth=json.loads(m[2002][1])
    check('original grant',auth['userMessage']=='01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc' and '同意，代转这次只读清点' in auth['raw'] and '噪声产物的存在性和既有回执' in auth['raw'])
    check('coordination','资源和验收你代批' in txt(m[13][1]))
    check('assignment',[v['id'] for v in json.loads(q[2008][1]) if v['role']=='denseowner']==[WHO])
    check('separation',any(v['role']=='nu118' and v['id']!=WHO for v in json.loads(q[2008][1])))
    check('clarification',any(v['role']=='denseowner' and '只查固定产物普通文件存在性' in v['prompt'] for v in json.loads(m[2019][1])))
    identity=json.loads(m[2200][1])
    check('custodian',identity['thread']==WHO)
    check('one authorized SHA',re.findall(r'CARD27_fixed_02\.sh[^\n]*?([0-9a-f]{64})',identity['text']),[PIN])
    check('fixed name explicitly approved',all(a in txt(doc) for a in ('只批原岗提出的 CARD27_fixed_02.sh','原 n0_118.py','禁止连接 241','原设备岗已查卡盘并退出','不打开标签')))
    check('resource slot returned', '实退并交还时段' in txt(m[2062][1]))
    receipt(m[2063][1],sha(m[2062][1]),'resource')
    check('other operation distinct',evidence(m[2062][1],19)==(m[2053][0],sha(m[2053][1])))
    check('original PC custody',D==A/'cl1330_dense/join30/event30/records/CARD27_BYTE27_original_pc' and X.name=='send118')
    check('prior receipt-free local role',not any(t.name.casefold().startswith('card27') for t in (K/'records').iterdir()) and not os.path.lexists(RC))
    check('original wrapper fresh name',RC.is_absolute() and (K/'records'/str(RC))==RC and RC.parent.resolve()==R and RC.parent.is_relative_to(D))
    b=pin(F,PIN,'approved script')
    check('LF verbatim',b'\r' not in b and b.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit 61\n') and b.isascii())
    for key in ('verify_admin','review_card'):
        line=src(D/'records'/(key+'.pre')).strip()
        check(key+' pre',line=='script='+sha((D/(key+'.py')).read_bytes())+' plan='+sha((D/(key+'.plan')).read_bytes()))
        check(key+' post',src(D/'records'/(key+'.post')).strip()=='script_same=True rc=0')
    check('prior scoped final attribution','Fixed final identities: True' in src(D/'records/admin.txt') and 'only final product paths expected True observed True' in src(D/'records/review_card.txt'))
    check('transfer of original duty','你接手 NDPNet 和 DenseTNT 训练准备（2）执行线' in src(D/'records/custody.txt'))
    report,report_h=evidence(m[2007][1],11)
    old=pin(report,report_h,'role admin basis')
    check('historic 288','matched all 288 markers' in txt(old) and 'three clean totals' in txt(old))
    check('wrapper identity',evidence(old,14)[0]==W)
    w=txt(pin(W,evidence(old,14)[1],'original wrapper'))
    check('wrapper run/exclusive',all(s in w for s in ('mode, name = sys.argv[1], sys.argv[2]',"assert mode == 'run'","(RECORDS / name).open('xb')","ssh('118', ['bash', '--noprofile', '--norc', '-s', '--', *args])","raw.replace(b'\\r\\n', b'\\n')","timeout=900","from transport import ssh","raise SystemExit(0 if code == 0 else 1)")))
    tr,trh=evidence(m[2062][1],17)
    pub,pubh=evidence(m[2062][1],18)
    check('original transport',tr==T/'cl820_labdrive_loader/exec/transport.py')
    ts=txt(pin(tr,trh,'118 route'))
    check('system SSH route',all(tag in ts for tag in ('StrictHostKeyChecking=yes','BatchMode=yes','IdentitiesOnly=yes','ForwardAgent=no','ClearAllForwardings=yes','UpdateHostKeys=no')))
    check('transport helper versus private entry', 'if __name__ == "__main__":' in ts and 'def ssh(host, command):' in ts and 'f"thsxw@{address}"' in ts and 'from transport import ssh' in w and 'import logged' not in w)
    check('public host binding',pub.name=='known_hosts_118_ed25519' and pub.relative_to(T).as_posix() in ts and pubh in ts)
    pin(pub,pubh,'public host')
    for n,h in [('commit_gate.py','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules.py','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505'),('gate_all.py','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),('README_v6.md','71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9')]:
        pin(G/n,h,'release v6 '+n)
    skill={n:h for n,h in (r.split() for r in txt(m[27][1]).strip().splitlines())}
    for n in ('research-core','research-analysis'):
        check('active '+n,sha((Path.home()/'.codex/skills'/n/'SKILL.md').read_bytes()),skill[n])
    for candidate in (D/'CARD27_markers_01.sh',D/'records/finals.part.inert',D/'records/namespace'):
        check('prior fixed source',candidate.is_file() and candidate.resolve()==candidate)
    job,h=evidence(q[2006][1],88)
    check('job fixed',job==A/'dense_subset118/code/subset_job.sh')
    shell=txt(pin(job,h,'writing rules'))
    j=PurePosixPath(re.search(r'^J=([^;]+);',shell,re.M)[1])
    store=PurePosixPath(re.search(r'^P=(\S+)$',shell,re.M)[1])
    sid=src(D/'records/namespace')
    check('session',re.fullmatch('[0-9]{8}T[0-9]{6}',sid) is not None)
    check('fixed directory roots',j.is_absolute() and store.is_absolute() and all("'"+el+"'" in txt(b) for root in (j,store) for el in root.parts[1:]))
    check('finite suffix',"'"+sid+"_a1_'+arm+'.sqlite'" in txt(b) and all("'"+v+"'" in txt(b) for v in SEEDS+ARM))
    marks=[j/'done'/(s+'_t%02d'%i) for s in SEEDS for i in range(96)]+[j/'done'/('total_'+s) for s in SEEDS]+[j/'FINISHED_288']
    files=[store/s/(s+'_t%02d_'%i+sid+'_a1_'+ar+'.sqlite') for s in SEEDS for ar in ARM for i in range(96)]
    check('marker and final counts',(len(marks),len(files),len(set(marks+files))),(292,1152,1444))
    check('no unresolved targets',all(a.is_absolute() and not any(v in a.as_posix() for v in ('*','?','[','..','\\','|','#','$',' ')) for a in marks+files))
    fromfiles={1:o,2:oc,3:p,4:pc,5:m[2002][0],6:m[2200][0],7:m[2019][0],8:m[2062][0],9:m[2063][0],10:q[2008][0],11:F,12:W,13:tr,14:pub,15:job,16:report,17:D/'verify_admin.py',18:D/'records/admin.txt',19:D/'review_card.py',20:D/'records/review_card.txt',21:D/'records/custody.txt',22:D/'records/namespace',23:m[1800][0],24:m[27][0],25:Path(__file__),26:X/'step0.plan',27:X/'terminal.py',28:X/'terminal.plan',29:X/'readback.py',30:X/'readback.plan',31:X/'care.ps1',32:X/'care.plan',33:R/'care.txt',34:D/'records/premises.txt',35:G/'gate_all.py',36:m[13][0],37:D/'records/review_card.pre',38:D/'records/review_card.post',39:D/'records/verify_admin.pre',40:D/'records/verify_admin.post'}
    def rel(f):return 'T5\\'+str(f.relative_to(T))
    access=['RUN | 118 | '+rel(F),'RUN | pc | '+rel(W)]
    access+=['READ | pc | '+rel(path) for path in fromfiles.values()]
    access+=['CHECK | pc | '+rel(RC),'WRITE | pc | '+rel(RC),'WRITE | pc | '+rel(R)]
    access+=['CHECK | 118 | '+e.as_posix() for e in marks+files]
    check('bounded parents',len(set(x.parent for x in marks+files))==5)
    claims=['C%02d | %s | %s | %s'%(i,'exec' if i in (11,12) else 'sha',rel(f),sha(f.read_bytes())) for i,f in fromfiles.items()]
    claims+=['C91 | plan | CARD27.active','C92 | plan | CARD27.terminal']
    fence=chr(96)*3
    lines=['# CARD27 DenseTNT 118 restricted execution page [C01][C02]',
        'Tier 1 - A false presence claim could misdirect scheduling or confuse a marker with a file. Preserve a gap and stop [C01][C03][C05][C07].',
        'Action: run [C11][C12][C13]',
        'Original custodian of the three seeds, after the resource slot returned. Taipei {{NOW}}. Same order, same role, single administrative slot. No BYTE27, device query, study or result read, card use or science inference [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C21][C23][C24][C36].',
        'C13 is the local import dependency of the C12 wrapper. The bound helper constructs its 118 command and checks the C14 public host pin. Its separate main entry, logging calls, unrelated host and preflight branches are excluded from execution [C01][C12][C13][C14][C91].',
        'Owner question one. Fixed append history determines the successful namespace. Permit parent metadata with no-follow handles along the named paths, then final component lstat. The list below consists of 288 shard markers, three totals, a completion marker and 1152 final regular-file names. CHECK on 118 means metadata without opening a target. No directory listing or content access [C01][C11][C15][C16][C17][C18][C19][C20][C22][C34][C37][C38][C39][C40][C91].',
        'Local T5 invocation after control handoff, release review and preflight. The original run argument holds a fresh absolute record name within the pre-existing owner custody boundary. Keep the wrapper, its exclusive create and the default records area unmodified. No output is placed under shared defaults. Keep console channels with the same owner [C01][C12][C13][C14][C31][C32][C33][C91].',
        fence+'text',
        'python -IB "'+str(W)+'" run "'+str(RC)+'" "'+str(F)+'"',
        fence,
        'Require bound request, original route and exclusive custody. On valid completion report PC start and end, wrapper and transport exits, errors, seedwise marker, total and arm coverage and slot return. No release of paths, evidence bytes or identities. Any discrepancy locks the operation and preserves the first record. No second call [C01][C11][C12][C25][C26][C27][C28][C29][C30][C35][C91][C92].',
        'SUPERSEDED-OK n0_118.py Original 118 run route expressly pinned in this directive.',
        'SUPERSEDED-OK transport.py Imported transport of the original wrapper, authenticated against the resource receipt.',
        'SUPERSEDED-OK subset_job.sh Historic file naming rules for the completed original job. Not run.',
        'SUPERSEDED-OK known_hosts_118_ed25519 Fixed historic public binding required by the approved route.',
        fence+'access',*access,fence,fence+'claims',*claims,fence,'']
    data='\n'.join(lines).encode('utf8')
    for path in (R/'original_draft.md',X/'CARD27_EXEC118.md'):
        with path.open('xb') as f:f.write(data)
    check('draft copy',sha((X/'CARD27_EXEC118.md').read_bytes()),sha(data))
    print('PC_STEP0_PASS',file=log)
if __name__=='__main__':
    with (R/'step0.txt').open('x',encoding='utf8') as log:
        try:submit()
        except Exception as e:
            print('HOLD',type(e).__name__,'line',traceback.extract_tb(e.__traceback__)[-1].lineno,file=log)
            raise SystemExit(1)